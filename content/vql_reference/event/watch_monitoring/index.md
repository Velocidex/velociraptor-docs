---
title: watch_monitoring
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Watch clients' monitoring log. This is an event plugin. This
  plugin will produce events from all clients.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/monitoring.go#L265" source_label="vql/server/flows/monitoring.go:265" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
artifact|The artifact to watch|string (required)
### Description

Watch clients' monitoring log. This is an event plugin. This
plugin will produce events from all clients.


