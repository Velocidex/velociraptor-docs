---
title: notebook_get
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Get a notebook.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/notebooks/get.go#L114" source_label="vql/server/notebooks/get.go:114" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
notebook_id|The id of the notebook to fetch|string (required)
verbose|Include more information|bool
### Description

Get a notebook.

