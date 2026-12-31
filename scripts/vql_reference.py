#!/usr/bin/python3

import argparse
import os
import json
import re
import yaml
import textwrap

pararegex = re.compile(r"^(.+?)\n\n", re.I | re.M | re.S)

# Base URL for source links. The VQL reference tracks Velociraptor's master
# branch, and metadata.File/Line in vql.yaml are generated from that tree.
REPOSITORY_URL = "https://github.com/Velocidex/velociraptor/blob/master"

# Build targets reported by `velociraptor vql export` (see getPlatforms() in
# bin/vql.go upstream). Used to collapse the common "available everywhere"
# case into a single "Platforms: All" pill.
ALL_PLATFORMS = frozenset([
    "darwin_amd64_cgo",
    "darwin_arm64_cgo",
    "linux_amd64_cgo",
    "linux_amd64_cgo_sumo",
    "linux_arm64_cgo",
    "windows_386_cgo",
    "windows_amd64_cgo",
])

PLATFORM_OS = {
    "darwin": ("macOS", "apple"),
    "linux": ("Linux", "linux"),
    "windows": ("Windows", "windows"),
}

PLATFORM_ARCH = {
    "amd64": "x86_64",
    "386": "32-bit",
    "arm64": "arm64",
    "arm": "ARM",
}

parser = argparse.ArgumentParser(description='Generate artifact documentation.')
parser.add_argument('--config', help='config file.', required=True)

parser.add_argument('definition_path',
                    help='A VQL reference definition file as produced by "velociraptor vql export".')

parser.add_argument('--reference_data', help='Path the the reference data.json to write".')

def CleanTypes(definitions):
    for item in definitions:
        if item["type"] == "Accessor":
            item["category"] = "accessors"

        for arg in item.get("args", []):
            arg["type"] = arg["type"].replace(
                "vfilter.", "").replace("accessors.OSPath", "OSPath")

def EnsureDirExists(dirname):
    try:
        os.mkdir(dirname)
    except: pass

def SaveDefinitions(filename, name, description, texts):
    with open(filename, "w") as fd:
        fd.write("""---
title: %s
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
%s
build:
  list: never
---

""" % (name, textwrap.indent(description, "  ")))
        for text in texts:
            fd.write(text)

def BuildSourceLink(item):
    """Return (url, label) for the definition's Go source, or ("", "")."""
    metadata = item.get("metadata") or {}
    filename = (metadata.get("File") or "").replace("\\", "/")
    while filename.startswith("./"):
        filename = filename[2:]
    line = str(metadata.get("Line") or "").strip()

    # Some definitions do not expose source metadata yet. vfilter paths point
    # outside the Velociraptor repository, so they cannot be linked directly.
    if not filename or filename == "Missing" or filename.startswith(".."):
        return "", ""

    url = "%s/%s" % (REPOSITORY_URL, filename)
    label = filename
    if line.isdigit():
        url += "#L%s" % line
        label += ":%s" % line

    return url, label


def BuildPlatformSpec(item):
    """Return a compact spec for the vql-meta shortcode.

    The spec is either "all" or a semicolon-separated list of
    "brand|label" groups, e.g. "apple|macOS (Intel, Apple Silicon)".
    """
    platforms = item.get("platforms") or []
    if not platforms:
        return ""

    if set(platforms) >= ALL_PLATFORMS:
        return "all"

    groups = {}
    order = []
    for platform in platforms:
        parts = platform.split("_")
        os_key = parts[0]
        arch = parts[1] if len(parts) > 1 else ""
        is_sumo = "sumo" in parts[2:]

        if os_key not in groups:
            groups[os_key] = []
            order.append(os_key)

        if is_sumo:
            if "Sumo" not in groups[os_key]:
                groups[os_key].append("Sumo")
            continue

        if os_key == "darwin":
            arch_label = {
                "amd64": "Intel",
                "arm64": "Apple Silicon",
            }.get(arch, arch)
        else:
            arch_label = PLATFORM_ARCH.get(arch, arch)

        if arch_label and arch_label not in groups[os_key]:
            groups[os_key].append(arch_label)

    specs = []
    for os_key in order:
        os_label, icon = PLATFORM_OS.get(os_key, (os_key, ""))
        archs = groups[os_key]
        # Keep Sumo at the end so normal architectures read first.
        archs = [a for a in archs if a != "Sumo"]
        if "Sumo" in groups[os_key]:
            archs.append("Sumo")
        if archs:
            label = "%s (%s)" % (os_label, ", ".join(archs))
        else:
            label = os_label
        specs.append("%s|%s" % (icon, label))

    return ";".join(specs)


def BuildDefinition(filename, item):
    """Returns a pair of filename and text."""
    # Store the text in its own file.
    dirname = os.path.join(os.path.dirname(filename), item["name"])
    EnsureDirExists(dirname)

    filename =  os.path.join(dirname, "index.md")
    description = item.get("description", "")

    platform_spec = BuildPlatformSpec(item)
    source_url, source_label = BuildSourceLink(item)

    meta_args = ['type="%s"' % item["type"]]
    if platform_spec:
        meta_args.append('platforms="%s"' % platform_spec)
    if source_url:
        meta_args.append('source_url="%s"' % source_url)
        meta_args.append('source_label="%s"' % source_label)

    result = "\n\n{{< vql-meta %s >}}\n\n" % " ".join(meta_args)

    permissions = item.get("metadata", {}).get("permissions")
    if permissions:
        result += '**Required permissions:** '
        result += ", ".join("`%s`" % p.strip() for p in permissions.split(","))
        result += "\n\n"

    if item.get("args"):
        result += ("Arg | Description | Type\n----|-------------|-----\n")
        for arg in item["args"]:
            name = arg["name"]
            arg_description = arg.get("description", "")
            type = arg["type"]
            if type == "":
                type = "string"
            if arg.get("repeated"):
                type = "list of "+type
            if arg.get("required"):
                type = type + " (required)"

            result+=("%s|%s|%s\n" % (name, arg_description, type))

        if item.get("free_form_args"):
            result+="`**`|Free Form Args|\n"

    if description:
        result+= ("### Description\n\n%s\n\n" % item.get("description", ""))

    return filename, result

def SaveDataJson(definitions):
    summary = []
    for item in definitions:
        item = item.copy()

        # Extract first paragraph
        m = pararegex.search(item.get("description", ""))
        if m:
            item["description"] = m.group(1)

        summary.append(item)

    with open(args.reference_data, "w") as fd:
        fd.write(json.dumps(summary, indent=4))
        print("Writing data.json in %s" % args.reference_data)

def convertNameToLURL(name):
    return name.lower()

if __name__ == "__main__" :
    args = parser.parse_args()

    definitions = yaml.safe_load(open(args.definition_path).read())
    CleanTypes(definitions)

    if args.reference_data:
        SaveDataJson(definitions)

    all_definitions = {}

    config = yaml.safe_load(open(args.config).read())
    for filename, file_config in config.items():
        EnsureDirExists(os.path.dirname(filename))
        with open(filename, "w") as fd:
            fd.write("""---
title: %s
weight: %s
linkTitle: %s
sitemap:
  disable: true
no_edit: true
no_children: true
---

%s""" % (file_config["title"], file_config["weight"],
         file_config.get("linktitle", file_config["title"]),
         file_config["description"]))

            children = []

            # Maps filenames and data
            files = dict()
            filenames = dict()
            def_map = dict()

            for definition in definitions:
                name = definition["name"]

                category = definition.get("category", "")
                if category == file_config["category"]:
                    item_filename, text = BuildDefinition(filename, definition)
                    old = files.get(item_filename, [])
                    old.append(text)
                    files[item_filename] = old
                    filenames[item_filename] = name
                    def_map[item_filename] = definition

                    children.append(definition)
                    all_definitions[name] = True

            for filename, texts in files.items():
                desc = def_map[filename].get("description", "")
                SaveDefinitions(filename, filenames.get(filename), desc, texts)

            fd.write("|Plugin/Function|Type|Description|\n|-|-|-|\n")
            for definition in sorted(children, key=lambda x: x.get("name")):
                first_description = re.split("\\.|$", definition.get("description", ""), maxsplit=1, flags=re.M)
                if first_description and len(first_description) > 0:
                    first_description = first_description[0]
                fd.write("|[%s](%s)|%s|%s|\n" % (
                    definition.get("name"),
                    convertNameToLURL(definition.get("name")),
                    definition.get("type", ""),
                    first_description))

    for item in definitions:
        name = item["name"]
        if not all_definitions.get(name):
            print("No category for definition %s" % name)
