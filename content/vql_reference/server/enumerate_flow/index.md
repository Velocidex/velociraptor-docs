---
title: enumerate_flow
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerate all the files that make up a flow.

  This includes the uploaded files, the result sets and the various
  metadata files that result flow state information.

  This plugin is mostly used for archiving or deleting a flow from
  the filestore.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/flows.go#L286" source_label="vql/server/flows/flows.go:286" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
client_id||string (required)
flow_id||string
### Description

Enumerate all the files that make up a flow.

This includes the uploaded files, the result sets and the various
metadata files that result flow state information.

This plugin is mostly used for archiving or deleting a flow from
the filestore.


