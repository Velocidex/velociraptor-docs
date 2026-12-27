---
title: flow_results
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Retrieve the results of a flow.

  This is similar to the source() plugin.

  ### Notes

  Since a collection can collect multiple artifacts you must
  specify the artifact you are interested in.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/results.go#L601" source_label="vql/server/flows/results.go:601" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
artifact|The artifact to retrieve|string
source|An optional source within the artifact.|string
flow_id|The hunt id to read.|string (required)
client_id|The client id to extract|string (required)
start_row|Start reading the result set from this row|int64
### Description

Retrieve the results of a flow.

This is similar to the source() plugin.

### Notes

Since a collection can collect multiple artifacts you must
specify the artifact you are interested in.


