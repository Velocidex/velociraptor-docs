---
title: parse_ese_catalog
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Opens an ESE file and dump the schema.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/ese/ese.go#L321" source_label="vql/parsers/ese/ese.go:321" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
file||OSPath (required)
accessor|The accessor to use.|string
### Description

Opens an ESE file and dump the schema.

