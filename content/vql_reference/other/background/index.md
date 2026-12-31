---
title: background
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Run a query in the background.

  All output from the query is discarded. The query will not wait
  for the background thread to exit - instead the background query
  will be cancelled when this query exists.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/golang/background.go#L60" source_label="vql/golang/background.go:60" >}}

Arg | Description | Type
----|-------------|-----
query|Run this query in the background.|StoredQuery
### Description

Run a query in the background.

All output from the query is discarded. The query will not wait
for the background thread to exit - instead the background query
will be cancelled when this query exists.


