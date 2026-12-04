---
title: tempfile
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Create a temporary file and write some data into it.

  The file will be automatically removed when the query completes.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/tempfile.go#L127" source_label="vql/filesystem/tempfile.go:127" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
data|Data to write in the tempfile.|list of string
extension|An extension to place in the tempfile.|string
permissions|Required permissions (e.g. 'x').|string
remove_last|If set we delay removal as much as possible.|bool
### Description

Create a temporary file and write some data into it.

The file will be automatically removed when the query completes.


