---
title: get_flow
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Gets flow details.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/flows.go#L356" source_label="vql/server/flows/flows.go:356" >}}

**Required permissions:** `COLLECT_CLIENT`, `COLLECT_SERVER`

Arg | Description | Type
----|-------------|-----
client_id||string (required)
flow_id||string
summary|If specified we fetch just the basic summary of the flow. This is a bit faster.|bool
### Description

Gets flow details.

