---
title: leveldb
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerate all items in a level db database
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/leveldb.go#L81" source_label="vql/parsers/leveldb.go:81" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
file|The path to the leveldb file.|OSPath
accessor|The accessor to use.|string
### Description

Enumerate all items in a level db database

