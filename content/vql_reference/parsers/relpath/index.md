---
title: relpath
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Return the relative path of .
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/paths.go#L138" source_label="vql/functions/paths.go:138" >}}

Arg | Description | Type
----|-------------|-----
path|Extract directory name of path|string (required)
base|The base of the path|string (required)
sep|Separator to use (default native)|string
### Description

Return the relative path of .

