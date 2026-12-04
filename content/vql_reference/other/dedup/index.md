---
title: dedup
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Dedups the query based on a column. This will suppress rows with identical values for the key column
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/common/dedup.go#L99" source_label="vql/common/dedup.go:99" >}}

Arg | Description | Type
----|-------------|-----
key|A column name to use as dedup key.|string (required)
query|Run this query to generate items.|StoredQuery (required)
timeout|LRU expires in this much time (default 60 sec).|uint64
size|Size of the LRU cache.|int64
### Description

Dedups the query based on a column. This will suppress rows with identical values for the key column

