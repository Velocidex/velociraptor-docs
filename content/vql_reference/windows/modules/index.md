---
title: modules
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerate Loaded DLLs.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="windows|Windows (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/process/vad.go#L101" source_label="vql/windows/process/vad.go:101" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
pid|The PID to dump out.|int64 (required)
### Description

Enumerate Loaded DLLs.

