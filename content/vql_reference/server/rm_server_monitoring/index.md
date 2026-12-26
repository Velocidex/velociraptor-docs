---
title: rm_server_monitoring
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Remove an artifact from the server monitoring table.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/monitoring/rm_monitoring.go#L147" source_label="vql/server/monitoring/rm_monitoring.go:147" >}}

**Required permissions:** `COLLECT_SERVER`

Arg | Description | Type
----|-------------|-----
artifact|The name of the artifact to remove|string (required)
### Description

Remove an artifact from the server monitoring table.

