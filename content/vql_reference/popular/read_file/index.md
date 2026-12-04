---
title: read_file
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Read files in chunks.

  This plugin reads a file in chunks and returns each chunks as a separate row.

  It is useful when we want to report file contents for small files like
  configuration files etc.

  The returned row contains the following columns: data, offset, filename

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/filesystem.go#L341" source_label="vql/filesystem/filesystem.go:341" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
length|Max length of the file to read.|int
offset|Where to read from the file.|int64
filename|One or more files to open.|OSPath (required)
accessor|An accessor to use.|string
### Description

Read a file into a string.



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/filesystem.go#L276" source_label="vql/filesystem/filesystem.go:276" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
chunk|length of each chunk to read from the file.|int
max_length|Max length of the file to read.|int
filenames|One or more files to open.|list of OSPath (required)
accessor|An accessor to use.|string
### Description

Read files in chunks.

This plugin reads a file in chunks and returns each chunks as a separate row.

It is useful when we want to report file contents for small files like
configuration files etc.

The returned row contains the following columns: data, offset, filename


