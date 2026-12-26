---
title: process_tracker_get
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Get a single process from the global tracker.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/process/pid.go#L46" source_label="vql/tools/process/pid.go:46" >}}

Arg | Description | Type
----|-------------|-----
id|Process ID.|string (required)
max_items|The maximum number of process entries to return (default 10)|int64
### Description

Get a single process from the global tracker.

