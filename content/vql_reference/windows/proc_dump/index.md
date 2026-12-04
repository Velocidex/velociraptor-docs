---
title: proc_dump
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Dumps process memory.

  Dumps a process into a crashdump. The crashdump file can be opened
  with the windows debugger as normal. The plugin returns the filename
  of the crash dump which is a temporary file - the file will be removed
  when the query completes, so if you want to hold on to it, you should
  use the upload() plugin to upload it to the server or otherwise copy
  it.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/process/dump.go#L139" source_label="vql/windows/process/dump.go:139" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
pid|The PID to dump out.|int64 (required)
### Description

Dumps process memory.

Dumps a process into a crashdump. The crashdump file can be opened
with the windows debugger as normal. The plugin returns the filename
of the crash dump which is a temporary file - the file will be removed
when the query completes, so if you want to hold on to it, you should
use the upload() plugin to upload it to the server or otherwise copy
it.


