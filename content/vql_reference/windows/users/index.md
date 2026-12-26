---
title: users
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Display information about workstation local users. This is obtained through the NetUserEnum() API.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/pslist/lookup_sid.go#L32" source_label="vql/pslist/lookup_sid.go:32" >}}

**Required permissions:** `MACHINE_STATE`

### Description

Display information about workstation local users. This is obtained through the NetUserEnum() API.

