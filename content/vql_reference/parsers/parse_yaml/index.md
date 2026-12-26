---
title: parse_yaml
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse yaml into an object.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/yaml.go#L148" source_label="vql/parsers/yaml.go:148" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|Yaml Filename|OSPath (required)
accessor|File accessor|string
schema|Json schema to use for validation.|list of string
### Description

Parse yaml into an object.

