---
title: read_reg_key
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  This is a convenience plugin which applies the globs to the registry
  accessor to find keys. For each key the plugin then lists all the
  values within it, and returns a row which has the value names as
  columns, while the cells contain the value's stat info (and data
  content available in the `Data` field).

  This makes it easier to access a bunch of related values at once.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/raw_registry.go#L119" source_label="vql/filesystem/raw_registry.go:119" >}}

Arg | Description | Type
----|-------------|-----
globs|Glob expressions to apply.|list of string
accessor|The accessor to use.|string
root|The root directory to glob from (default '/').|OSPath
### Description

This is a convenience plugin which applies the globs to the registry
accessor to find keys. For each key the plugin then lists all the
values within it, and returns a row which has the value names as
columns, while the cells contain the value's stat info (and data
content available in the `Data` field).

This makes it easier to access a bunch of related values at once.


