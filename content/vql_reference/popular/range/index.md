---
title: range
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Iterate over range.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/plugins/range.go#L58" source_label="plugins/range.go:58" >}}

Arg | Description | Type
----|-------------|-----
start|Start index (0 based - default 0)|int64
end|End index (0 based)|int64 (required)
step|Step (default 1)|int64
### Description

Iterate over range.

