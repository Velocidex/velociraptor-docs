---
title: flatten
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Flatten the columns in query. If any column repeats then we repeat the entire row once for each item.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/plugins/flatten.go#L124" source_label="plugins/flatten.go:124" >}}

Arg | Description | Type
----|-------------|-----
query||StoredQuery (required)
### Description

Flatten the columns in query. If any column repeats then we repeat the entire row once for each item.

