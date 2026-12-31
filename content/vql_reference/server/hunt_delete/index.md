---
title: hunt_delete
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Delete a hunt. 
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/hunts/delete.go#L178" source_label="vql/server/hunts/delete.go:178" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
hunt_id||string (required)
really_do_it||bool
workers|Delete with this many workers (default 2)|int64
archive|Set this to only archive the hunt - it will still be accessible but will be hidden from the GUI|bool
### Description

Delete a hunt. 

