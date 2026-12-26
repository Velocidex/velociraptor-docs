---
title: stat
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Get file information. Unlike glob() this does not support wildcards.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/filesystem.go#L442" source_label="vql/filesystem/filesystem.go:442" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|One or more files to open.|OSPath (required)
accessor|An accessor to use.|string
### Description

Get file information. Unlike glob() this does not support wildcards.

