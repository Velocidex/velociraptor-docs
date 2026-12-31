---
title: similarity
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Compare two Dicts for similarity.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/similarity.go#L84" source_label="vql/functions/similarity.go:84" >}}

Arg | Description | Type
----|-------------|-----
set1|The first set to compare.|ordereddict.Dict (required)
set2|The second set to compare.|ordereddict.Dict (required)
### Description

Compare two Dicts for similarity.

