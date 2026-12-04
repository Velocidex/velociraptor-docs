---
title: rekey
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Causes the client to rekey and regenerate a new client ID. DANGEROUS! This
  will change the client's identity and it will appear as a new client in the
  GUI.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/rekey.go#L107" source_label="vql/tools/rekey.go:107" >}}

**Required permissions:** `EXECVE`

Arg | Description | Type
----|-------------|-----
wait|Wait this long before rekeying the client.|int64
### Description

Causes the client to rekey and regenerate a new client ID. DANGEROUS! This
will change the client's identity and it will appear as a new client in the
GUI.


