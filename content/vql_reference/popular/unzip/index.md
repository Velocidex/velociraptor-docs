---
title: unzip
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Unzips a file into a directory.

  This plugin supports a number of compression formats:
  1. Zip files
  2. Tar gz files.

  The type of the file will be detected by the file extension, or
  else you can force a type using the `type` parameter (`tgz` or
  `zip`).

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/unzip.go#L299" source_label="vql/tools/unzip.go:299" >}}

**Required permissions:** `FILESYSTEM_WRITE`, `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|File to unzip.|OSPath (required)
accessor|The accessor to use|string
filename_filter|Only extract members matching this regex filter.|string
output_directory|Where to unzip to|string (required)
type|The type of file (default autodetected from file extension - zip or tgz or tar.gz).|string
### Description

Unzips a file into a directory.

This plugin supports a number of compression formats:
1. Zip files
2. Tar gz files.

The type of the file will be detected by the file extension, or
else you can force a type using the `type` parameter (`tgz` or
`zip`).


