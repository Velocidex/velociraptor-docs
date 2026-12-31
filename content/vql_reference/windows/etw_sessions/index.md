---
title: etw_sessions
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerates all active ETW sessions
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="windows|Windows (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/etw/etw_sessions.go#L151" source_label="vql/windows/etw/etw_sessions.go:151" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
count|The count of sessions to retrieve (default 64) |uint64
### Description

Enumerates all active ETW sessions

