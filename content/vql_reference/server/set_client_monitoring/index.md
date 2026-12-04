---
title: set_client_monitoring
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Sets the current client monitoring state.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/monitoring/event_monitoring.go#L151" source_label="vql/server/monitoring/event_monitoring.go:151" >}}

**Required permissions:** `COLLECT_CLIENT`

Arg | Description | Type
----|-------------|-----
value|The Value to set|Any (required)
### Description

Sets the current client monitoring state.

