---
title: set_server_monitoring
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Sets the current server monitoring state.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/monitoring/event_monitoring.go#L297" source_label="vql/server/monitoring/event_monitoring.go:297" >}}

**Required permissions:** `COLLECT_SERVER`

Arg | Description | Type
----|-------------|-----
value|The Value to set|Any (required)
### Description

Sets the current server monitoring state.

