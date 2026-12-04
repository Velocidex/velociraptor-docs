---
title: favorites_delete
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Delete a favorite.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/favorites/delete.go#L75" source_label="vql/server/favorites/delete.go:75" >}}

Arg | Description | Type
----|-------------|-----
name|A name for this collection template.|string (required)
type|The type of favorite.|string (required)
### Description

Delete a favorite.

