---
title: inventory_get
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Get tool info from inventory service.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/inventory.go#L214" source_label="vql/server/inventory.go:214" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
tool||string (required)
version||string
probe|If specified we only probe the tool definition without materializing|bool
### Description

Get tool info from inventory service.

