---
title: srum_lookup_id
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Lookup a SRUM id.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/ese/ese.go#L60" source_label="vql/parsers/ese/ese.go:60" >}}

Arg | Description | Type
----|-------------|-----
file||OSPath (required)
accessor|The accessor to use.|string
id||int64 (required)
### Description

Lookup a SRUM id.

