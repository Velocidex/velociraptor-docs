---
title: getpid
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Returns the current pid of the Velociraptor process.

  This is typically used to exclude analysis from our own process.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/pid.go#L50" source_label="vql/functions/pid.go:50" >}}

**Required permissions:** `MACHINE_STATE`

### Description

Returns the current pid of the Velociraptor process.

This is typically used to exclude analysis from our own process.


