---
title: pathspec
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Create a structured path spec to pass to certain accessors.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/pathspec.go#L149" source_label="vql/filesystem/pathspec.go:149" >}}

Arg | Description | Type
----|-------------|-----
DelegateAccessor|An accessor to use.|string
DelegatePath|A delegate to pass to the accessor.|string
Delegate|A delegate to pass to the accessor (must be another pathspec).|LazyExpr
Path|A path to open.|Any
parse|Alternatively parse the pathspec from this string.|string
path_type|Type of path this is (windows,linux,registry,ntfs).|string
accessor|The accessor to use to parse the path with|string
### Description

Create a structured path spec to pass to certain accessors.

