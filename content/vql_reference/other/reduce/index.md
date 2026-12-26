---
title: reduce
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Apply a lambda function on each item and return the accumulator. The lambda is expected to receive the accumulator and the item. For example `(acc, x)=>acc + x`
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/functional/reduce.go#L33" source_label="vql/functions/functional/reduce.go:33" >}}

Arg | Description | Type
----|-------------|-----
items|A list of items to apply the lambda on|Any (required)
lambda|A VQL Lambda to apply on each item|Lambda
### Description

Apply a lambda function on each item and return the accumulator. The lambda is expected to receive the accumulator and the item. For example `(acc, x)=>acc + x`

