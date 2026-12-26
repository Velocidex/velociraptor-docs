---
title: slice
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Slice an array.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/lists.go#L235" source_label="vql/functions/lists.go:235" >}}

Arg | Description | Type
----|-------------|-----
list|A list of items to slice|Any (required)
start|Start index (0 based)|uint64 (required)
end|End index (0 based)|uint64 (required)
### Description

Slice an array.

