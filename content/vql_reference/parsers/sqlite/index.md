---
title: sqlite
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Opens an SQLite file and run a query against it.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/sql/sqlite.go#L61" source_label="vql/parsers/sql/sqlite.go:61" >}}

Arg | Description | Type
----|-------------|-----
file||OSPath (required)
accessor|The accessor to use.|string
query||string (required)
args||Any
### Description

Opens an SQLite file and run a query against it.

