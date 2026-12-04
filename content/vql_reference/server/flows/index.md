---
title: flows
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Retrieve the flows launched on each client.

  Each flow record will include the creator of the flow, the request
  and metadata about the collection.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/flows.go#L140" source_label="vql/server/flows/flows.go:140" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
client_id||string (required)
flow_id||string
summary|If specified we fetch just the basic summary of the flow. This is a bit faster.|bool
### Description

Retrieve the flows launched on each client.

Each flow record will include the creator of the flow, the request
and metadata about the collection.


