---
title: plist
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse plist file
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/plist.go#L44" source_label="vql/parsers/plist.go:44" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
file|A list of files to parse.|OSPath (required)
accessor|The accessor to use.|string
### Description

Parse plist file

