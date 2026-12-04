---
title: js_call
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Compile and run javascript code.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/js.go#L155" source_label="vql/tools/js.go:155" >}}

Arg | Description | Type
----|-------------|-----
func|JS function to call.|string (required)
args|Positional args for the function.|Any
key|If set use this key to cache the JS VM.|string
### Description

Compile and run javascript code.

