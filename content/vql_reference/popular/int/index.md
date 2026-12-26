---
title: int
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Truncate to an integer.

  If provided a string, the function will try to parse it into an integer.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/ints.go#L86" source_label="vql/functions/ints.go:86" >}}

Arg | Description | Type
----|-------------|-----
int|The integer to round|Any
### Description

Truncate to an integer.

If provided a string, the function will try to parse it into an integer.


