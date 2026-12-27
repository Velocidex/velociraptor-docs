---
title: profile
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Returns a profile dump from the running process.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/golang/profile.go#L262" source_label="vql/golang/profile.go:262" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
type|A regex of the profile types to collect (default all). Types are the Go runtime profiles (allocs block goroutine heap mutex profile trace) and all the registered debug profile writers (e.g. logs RecentQueries Metrics).|string
debug|Debug level for the Go runtime profiles|int64
duration|Duration of the CPU profile and trace samples (default 30 sec)|int64
### Description

Returns a profile dump from the running process.

