---
title: parse_journald
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse a journald file.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/journald/journald.go#L33" source_label="vql/parsers/journald/journald.go:33" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|A list of journal log files to parse.|list of OSPath (required)
accessor|The accessor to use.|string
raw|Emit raw events (not parsed).|bool
start_time|Only parse events newer than this time (default all times).|time.Time
end_time|Only parse events older than this time (default all times).|time.Time
### Description

Parse a journald file.

