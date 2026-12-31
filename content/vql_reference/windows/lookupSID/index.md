---
title: lookupSID
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Get information about the SID.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/pslist/lookup_sid.go#L21" source_label="vql/pslist/lookup_sid.go:21" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
sid|A SID to lookup using LookupAccountSid |string (required)
### Description

Get information about the SID.

