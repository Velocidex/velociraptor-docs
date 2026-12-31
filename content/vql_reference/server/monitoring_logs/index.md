---
title: monitoring_logs
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Retrieve log messages from client event monitoring for the specified client id and artifact
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/monitoring/monitoring_logs.go#L146" source_label="vql/server/monitoring/monitoring_logs.go:146" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
client_id|The client id to extract|string (required)
artifact|The name of the artifact collection to fetch|string (required)
source|An optional named source within the artifact|string
start_time|Start return events from this date (for event sources)|Any
end_time|Stop end events reach this time (event sources).|Any
### Description

Retrieve log messages from client event monitoring for the specified client id and artifact

