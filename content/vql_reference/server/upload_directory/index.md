---
title: upload_directory
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Upload a file to an upload directory. The final filename will be
  the output directory path followed by the filename path.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/networking/upload.go#L247" source_label="vql/networking/upload.go:247" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
file|The file to upload|OSPath (required)
name|Filename to be stored within the output directory|OSPath
accessor|The accessor to use|string
output|An output directory to store files in.|string (required)
mtime|Modified time to set the output file.|Any
atime|Access time to set the output file.|Any
ctime|Change time to set the output file.|Any
btime|Birth time to set the output file.|Any
### Description

Upload a file to an upload directory. The final filename will be
the output directory path followed by the filename path.


