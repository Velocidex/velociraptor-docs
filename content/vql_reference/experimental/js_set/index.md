---
title: js_set
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Set a variables value in the JS VM.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/js.go#L214" source_label="vql/tools/js.go:214" >}}

Arg | Description | Type
----|-------------|-----
var|The variable to set inside the JS VM.|string (required)
value|The value to set inside the VM.|Any (required)
key|If set use this key to cache the JS VM.|string
### Description

Set a variables value in the JS VM.

