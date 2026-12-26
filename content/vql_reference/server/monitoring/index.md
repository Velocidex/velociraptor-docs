---
title: monitoring
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Extract monitoring log from a client.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/monitoring.go#L157" source_label="vql/server/flows/monitoring.go:157" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
client_id|The client id to extract|string (required)
artifact|The name of the event artifact to read|string (required)
source|An optional named source within the artifact|string
start_time|Start return events from this date (for event sources)|Any
end_time|Stop end events reach this time (event sources).|Any
start_row|Start reading the result set from this row|int64
### Description

Extract monitoring log from a client.


