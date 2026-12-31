---
title: sql
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Run queries against sqlite, mysql, and postgres databases
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/sql/sql.go#L236" source_label="vql/parsers/sql/sql.go:236" >}}

**Required permissions:** `FILESYSTEM_READ`, `NETWORK`

Arg | Description | Type
----|-------------|-----
driver|sqlite, mysql,or postgres|string (required)
connstring|SQL Connection String|string
file|Required if using sqlite driver|OSPath
accessor|The accessor to use if using sqlite|string
query||string (required)
args||Any
### Description

Run queries against sqlite, mysql, and postgres databases

