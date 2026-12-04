---
title: for
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Iterate over a list.

  DEPRECATED - use foreach() instead.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="linux|Linux (x86_64)" >}}

Arg | Description | Type
----|-------------|-----
var|The variable to assign.|string (required)
foreach|The variable to iterate over.|StoredQuery (required)
query|Run this query over the item.|StoredQuery
### Description

Iterate over a list.

DEPRECATED - use foreach() instead.


