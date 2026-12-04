---
title: rm
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Remove a file from the filesystem using the API.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/rm.go#L103" source_label="vql/filesystem/rm.go:103" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
filename|Filename to remove.|string (required)
### Description

Remove a file from the filesystem using the API.

