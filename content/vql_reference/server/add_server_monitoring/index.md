---
title: add_server_monitoring
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Adds a new artifact to the server monitoring table.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/monitoring/add_monitoring.go#L301" source_label="vql/server/monitoring/add_monitoring.go:301" >}}

**Required permissions:** `COLLECT_SERVER`

Arg | Description | Type
----|-------------|-----
artifact|The name of the artifact to add|string (required)
parameters|A dict of artifact parameters|LazyExpr
### Description

Adds a new artifact to the server monitoring table.

