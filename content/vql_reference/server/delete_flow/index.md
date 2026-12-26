---
title: delete_flow
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Delete all the files that make up a flow.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/delete.go#L94" source_label="vql/server/flows/delete.go:94" >}}

**Required permissions:** `DELETE_RESULTS`

Arg | Description | Type
----|-------------|-----
flow_id||string (required)
client_id||string (required)
really_do_it||bool
sync|If specified we ensure data is available immediately|bool
### Description

Delete all the files that make up a flow.

