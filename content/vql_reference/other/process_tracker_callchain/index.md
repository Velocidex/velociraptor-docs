---
title: process_tracker_callchain
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Get a call chain from the global process tracker.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/process/callchain.go#L48" source_label="vql/tools/process/callchain.go:48" >}}

Arg | Description | Type
----|-------------|-----
id|Process ID.|string (required)
max_items|The maximum number of process entries to return (default 10)|int64
### Description

Get a call chain from the global process tracker.

