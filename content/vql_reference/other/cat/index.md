---
title: cat
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Read files in chunks.

  This is mostly useful for character devices on Linux or special files which can not be read in blocks.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/cat.go#L125" source_label="vql/filesystem/cat.go:125" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|File to open.|OSPath (required)
accessor|An accessor to use.|string
chunk|length of each chunk to read from the file.|int
timeout|If specified we abort reading after this much time.|int
### Description

Read files in chunks.

This is mostly useful for character devices on Linux or special files which can not be read in blocks.

