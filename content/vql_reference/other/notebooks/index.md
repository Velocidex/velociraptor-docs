---
title: notebooks
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  List all notebooks
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/notebooks/list.go#L109" source_label="vql/server/notebooks/list.go:109" >}}

**Required permissions:** `SERVER_ADMIN`, `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
all|List all notebooks, not just the ones shared with the user|bool
### Description

List all notebooks

