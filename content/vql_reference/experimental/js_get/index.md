---
title: js_get
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Get a variable's value from the JS VM.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/js.go#L262" source_label="vql/tools/js.go:262" >}}

Arg | Description | Type
----|-------------|-----
var|The variable to get from the JS VM.|string (required)
key|If set use this key to cache the JS VM.|string
### Description

Get a variable's value from the JS VM.

