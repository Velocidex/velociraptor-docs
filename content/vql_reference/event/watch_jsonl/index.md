---
title: watch_jsonl
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Watch a jsonl file and stream events from it.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/json.go#L696" source_label="vql/parsers/json.go:696" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|A list of log files to parse.|list of OSPath (required)
accessor|The accessor to use.|string
buffer_size|Maximum size of line buffer.|int
### Description

Watch a jsonl file and stream events from it.

