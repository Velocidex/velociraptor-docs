---
title: reg_set_value
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Set a value in the registry.
build:
  list: never
---



{{< vql-meta type="Function" platforms="windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/registry/write.go#L134" source_label="vql/windows/registry/write.go:134" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
path|Registry value path.|string (required)
value|Value to set|LazyExpr (required)
type|Type to set (SZ, DWORD, QWORD)|string (required)
create|Set to create missing intermediate keys|bool
### Description

Set a value in the registry.

