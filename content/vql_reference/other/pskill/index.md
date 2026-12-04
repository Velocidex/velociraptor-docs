---
title: pskill
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Kill the specified process.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/pskill.go#L72" source_label="vql/functions/pskill.go:72" >}}

**Required permissions:** `EXECVE`

Arg | Description | Type
----|-------------|-----
pid|A pid to kill.|int64 (required)
### Description

Kill the specified process.

