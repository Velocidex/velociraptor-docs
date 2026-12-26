---
title: rm_client_monitoring
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Remove an artifact from the client monitoring table.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/monitoring/rm_monitoring.go#L80" source_label="vql/server/monitoring/rm_monitoring.go:80" >}}

**Required permissions:** `COLLECT_CLIENT`

Arg | Description | Type
----|-------------|-----
artifact|The name of the artifact to remove from the event table|string (required)
label|Remove the artifact from this label group (default the 'all'  group)|string
### Description

Remove an artifact from the client monitoring table.

