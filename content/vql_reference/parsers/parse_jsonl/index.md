---
title: parse_jsonl
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parses a line oriented json file.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/json.go#L272" source_label="vql/parsers/json.go:272" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|JSON file to open|OSPath (required)
accessor|The accessor to use|string
### Description

Parses a line oriented json file.

