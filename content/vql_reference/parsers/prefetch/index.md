---
title: prefetch
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parses a prefetch file.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/prefetch.go#L109" source_label="vql/parsers/prefetch.go:109" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|A list of event log files to parse.|list of OSPath (required)
accessor|The accessor to use.|string
### Description

Parses a prefetch file.

