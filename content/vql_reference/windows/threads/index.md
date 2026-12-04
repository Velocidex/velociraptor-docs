---
title: threads
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerate threads in a process.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="windows|Windows (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/process/thread.go#L231" source_label="vql/windows/process/thread.go:231" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
pid|The PID to get the thread for.|int64 (required)
### Description

Enumerate threads in a process.

