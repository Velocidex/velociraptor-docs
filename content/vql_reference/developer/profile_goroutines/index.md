---
title: profile_goroutines
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerates all running goroutines.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/golang/goroutines.go#L134" source_label="vql/golang/goroutines.go:134" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
verbose|Emit information in verbose form.|bool
### Description

Enumerates all running goroutines.

