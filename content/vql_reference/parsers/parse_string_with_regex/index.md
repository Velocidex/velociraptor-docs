---
title: parse_string_with_regex
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse a string with a set of regex and extract fields. Returns a dict with fields populated from all regex capture variables.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/regexparser.go#L258" source_label="vql/parsers/regexparser.go:258" >}}

Arg | Description | Type
----|-------------|-----
string|A string to parse.|string (required)
regex|The regex to apply.|list of string (required)
### Description

Parse a string with a set of regex and extract fields. Returns a dict with fields populated from all regex capture variables.

