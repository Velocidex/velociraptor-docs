---
title: path_join
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Build a path by joining all components.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/paths.go#L196" source_label="vql/functions/paths.go:196" >}}

Arg | Description | Type
----|-------------|-----
components|Path components to join.|list of Any (required)
sep|Separator to use (default /)|string
path_type|Type of path (e.g. 'windows')|string
### Description

Build a path by joining all components.

