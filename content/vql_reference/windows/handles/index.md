---
title: handles
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerate process handles.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="windows|Windows (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/process/handles.go#L131" source_label="vql/windows/process/handles.go:131" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
pid|If specified only get handles from these PIDs.|uint64
types|If specified only get handles of this type.|list of string
### Description

Enumerate process handles.


