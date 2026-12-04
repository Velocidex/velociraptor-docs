---
title: parse_ese
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Opens an ESE file and dump a table.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/ese/ese.go#L243" source_label="vql/parsers/ese/ese.go:243" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
file||OSPath (required)
accessor|The accessor to use.|string
table|A table name to dump|string (required)
### Description

Opens an ESE file and dump a table.

