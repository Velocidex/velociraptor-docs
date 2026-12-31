---
title: js
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Compile and run javascript code.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/js.go#L93" source_label="vql/tools/js.go:93" >}}

Arg | Description | Type
----|-------------|-----
js|The body of the javascript code.|string (required)
key|If set use this key to cache the JS VM.|string
### Description

Compile and run javascript code.

