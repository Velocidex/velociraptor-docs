---
title: plist
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parses a plist file.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/plist.go#L117" source_label="vql/parsers/plist.go:117" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
file|A list of files to parse.|list of OSPath (required)
accessor|The accessor to use.|string
### Description

Parses a plist file.

