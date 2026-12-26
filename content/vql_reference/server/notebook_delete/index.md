---
title: notebook_delete
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Delete a notebook with all its cells. 
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/notebooks/delete.go#L82" source_label="vql/server/notebooks/delete.go:82" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
notebook_id||string (required)
really_do_it||bool
### Description

Delete a notebook with all its cells. 

