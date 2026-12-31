---
title: substr
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Create a substring from a string

  If start is not provided, the beginning of the string is used.
  If end is not provided, the end of the string are used.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/strings.go#L130" source_label="vql/functions/strings.go:130" >}}

Arg | Description | Type
----|-------------|-----
str|The string to shorten|string (required)
start|Beginning index of substring|int
end|End index of substring|int
### Description

Create a substring from a string

If start is not provided, the beginning of the string is used.
If end is not provided, the end of the string are used.


