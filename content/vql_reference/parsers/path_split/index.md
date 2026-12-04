---
title: path_split
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Split a path into components. Note this is more complex than just split() because it takes into account path escaping.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/paths.go#L234" source_label="vql/functions/paths.go:234" >}}

Arg | Description | Type
----|-------------|-----
path|Path to split into components.|Any (required)
path_type|Type of path (e.g. 'windows')|string
### Description

Split a path into components. Note this is more complex than just split() because it takes into account path escaping.

