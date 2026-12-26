---
title: parse_pst
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse a PST file and extract email data.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/pst_parser.go#L219" source_label="vql/parsers/pst_parser.go:219" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|The PST file to parse.|OSPath (required)
accessor|The accessor to use|string
raw|If set we emit the raw message object for all objects|bool
### Description

Parse a PST file and extract email data.

