---
title: parse_unified_logs
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parses MACOS unified logs.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/unified_logs/parse_unified_logs.go#L101" source_label="vql/parsers/unified_logs/parse_unified_logs.go:101" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
base|A base directory containing all the required files (.tracev3, .timesync, uuidtext, dsc).|OSPath (required)
accessor|The accessor to use.|string
threads|The number of threads to use (defalut 5).|int64
### Description

Parses MACOS unified logs.

