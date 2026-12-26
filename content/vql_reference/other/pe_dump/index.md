---
title: pe_dump
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Dump a PE file from process memory.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/pe_dump.go#L35" source_label="vql/parsers/pe_dump.go:35" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
pid|The pid to dump.|uint64 (required)
base_offset|The offset in the file for the base address.|int64 (required)
in_memory|By default we store to a tempfile and return the path. If this option is larger than 0, we prepare the file in a memory buffer at the specified limit, to avoid AV alerts on disk access.|uint64
### Description

Dump a PE file from process memory.

