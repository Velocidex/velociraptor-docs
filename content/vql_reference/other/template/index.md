---
title: template
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Expand a Go style template .
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/template.go#L120" source_label="vql/tools/template.go:120" >}}

Arg | Description | Type
----|-------------|-----
template|A Go Template compatible string.|string (required)
expansion|An object to be expanded into the template.|ordereddict.Dict (required)
html|Use when the output should be html escaped.|bool
### Description

Expand a Go style template .

