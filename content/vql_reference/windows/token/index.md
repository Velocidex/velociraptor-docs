---
title: token
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Extract process token.
build:
  list: never
---



{{< vql-meta type="Function" platforms="windows|Windows (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/process/token.go#L227" source_label="vql/windows/process/token.go:227" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
pid|The PID to get the token for.|int64 (required)
### Description

Extract process token.

