---
title: remap
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Apply a remapping configuration to the root scope.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/remapping/remapping.go#L115" source_label="vql/remapping/remapping.go:115" >}}

Arg | Description | Type
----|-------------|-----
config|A Valid remapping configuration in YAML format|string (required)
copy|Accessors to copy to the new scope|list of string
clear|If set we clear all accessors from the device manager|bool
### Description

Apply a remapping configuration to the root scope.

