---
title: org_delete
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Deletes an Org from the server.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/orgs/delete.go#L88" source_label="vql/server/orgs/delete.go:88" >}}

**Required permissions:** `ORG_ADMIN`

Arg | Description | Type
----|-------------|-----
org|The org ID to delete.|string (required)
really_do_it|If not specified, just show what org will be removed|bool
### Description

Deletes an Org from the server.

