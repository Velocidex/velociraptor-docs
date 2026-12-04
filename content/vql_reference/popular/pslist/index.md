---
title: pslist
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerate running processes.

  When specifying the pid this operation is much faster so if you are
  interested in specific processes, the pid should be
  specified. Otherwise, the plugin returns all processes one on each
  row.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/pslist/pslist.go#L21" source_label="vql/pslist/pslist.go:21" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
pid|A process ID to list. If not provided list all processes.|int64
### Description

Enumerate running processes.

When specifying the pid this operation is much faster so if you are
interested in specific processes, the pid should be
specified. Otherwise, the plugin returns all processes one on each
row.


