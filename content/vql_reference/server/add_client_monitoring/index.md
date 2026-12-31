---
title: add_client_monitoring
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Adds a new artifact to the client monitoring table.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/monitoring/add_monitoring.go#L139" source_label="vql/server/monitoring/add_monitoring.go:139" >}}

**Required permissions:** `COLLECT_CLIENT`

Arg | Description | Type
----|-------------|-----
artifact|The name of the artifact to add|string (required)
parameters|A dict of artifact parameters|LazyExpr
label|Add the artifact to this label group (default all)|string
### Description

Adds a new artifact to the client monitoring table.

