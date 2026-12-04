---
title: reg_rm_value
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Removes a value in the registry.
build:
  list: never
---



{{< vql-meta type="Function" platforms="windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/registry/write.go#L206" source_label="vql/windows/registry/write.go:206" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
path|Registry value path.|string (required)
### Description

Removes a value in the registry.

