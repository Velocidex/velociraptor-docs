---
title: efivariables
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Enumerate efi variables.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/efi/efivariables.go#L85" source_label="vql/efi/efivariables.go:85" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
namespace|Variable namespace.|string
name|Variable name|string
value|Read variable value|bool
### Description

Enumerate efi variables.

