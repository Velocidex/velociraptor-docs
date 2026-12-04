---
title: map
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Apply a map on a list of items.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/functional/map.go#L25" source_label="vql/functions/functional/map.go:25" >}}

Arg | Description | Type
----|-------------|-----
items|A list of items to apply the lambda on|Any (required)
lambda|A VQL Lambda to apply on each item|Lambda
### Description

Apply a map on a list of items.

