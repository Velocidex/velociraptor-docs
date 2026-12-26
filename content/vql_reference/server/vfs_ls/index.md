---
title: vfs_ls
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  List directory and build a VFS object.

  This plugin is probably only useful as part of the
  System.VFS.ListDirectory artifact.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/vfs.go#L154" source_label="vql/filesystem/vfs.go:154" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
path|The directory to refresh.|OSPath
components|Alternatively a list of path components can be given.|list of string
accessor|An accessor to use.|string
depth|Depth of directory to list (default 0).|int64
### Description

List directory and build a VFS object.

This plugin is probably only useful as part of the
System.VFS.ListDirectory artifact.


