---
title: reg_rm_key
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Removes a key and all its values from the registry.
build:
  list: never
---



{{< vql-meta type="Function" platforms="windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/registry/write.go#L276" source_label="vql/windows/registry/write.go:276" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
path|Registry key path.|string (required)
### Description

Removes a key and all its values from the registry.

