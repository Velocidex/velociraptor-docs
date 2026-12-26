---
title: flow_logs
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Retrieve the query logs of a flow.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/logs.go#L84" source_label="vql/server/flows/logs.go:84" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
flow_id|The flow id to read.|string (required)
client_id|The client id to extract|string (required)
### Description

Retrieve the query logs of a flow.

