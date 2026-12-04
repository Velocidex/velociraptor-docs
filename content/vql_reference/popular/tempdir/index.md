---
title: tempdir
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Create a temporary directory. The directory will be removed when the query ends.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/tempfile.go#L192" source_label="vql/filesystem/tempfile.go:192" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
remove_last|If set we delay removal as much as possible.|bool
### Description

Create a temporary directory. The directory will be removed when the query ends.

