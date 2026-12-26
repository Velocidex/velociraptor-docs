---
title: split
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Splits a string into an array based on a regexp separator.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/functions/functions.go#L89" source_label="functions/functions.go:89" >}}

Arg | Description | Type
----|-------------|-----
string|The value to split|string (required)
sep|The separator regex that will be used to split|string
sep_string|The separator as string that will be used to split|string
### Description

Splits a string into an array based on a regexp separator.

