---
title: file_store_delete
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Delete file store paths.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/file_store.go#L148" source_label="vql/server/file_store.go:148" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
path|A VFS path to remove|LazyExpr (required)
### Description

Delete file store paths.


