---
title: client_delete
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Delete all information related to a client from the filestore.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/clients/delete.go#L109" source_label="vql/server/clients/delete.go:109" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
client_id||string (required)
really_do_it||bool
### Description

Delete all information related to a client from the filestore.


