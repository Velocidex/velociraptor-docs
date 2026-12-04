---
title: cancel_flow
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Cancels the flow.

  This sends the client an immediate cancellation message and stops
  the flow. It also removes any outstanding requests for the client
  if there are any.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/flows.go#L210" source_label="vql/server/flows/flows.go:210" >}}

**Required permissions:** `COLLECT_SERVER`, `COLLECT_CLIENT`

Arg | Description | Type
----|-------------|-----
client_id||string (required)
flow_id||string
### Description

Cancels the flow.

This sends the client an immediate cancellation message and stops
the flow. It also removes any outstanding requests for the client
if there are any.


