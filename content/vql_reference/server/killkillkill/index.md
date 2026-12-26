---
title: killkillkill
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Sends a kill message to the client and forces a restart - this is very aggressive!

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/kill.go#L98" source_label="vql/server/kill.go:98" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
client_id||string (required)
### Description

Sends a kill message to the client and forces a restart - this is very aggressive!


