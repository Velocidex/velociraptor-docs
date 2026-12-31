---
title: str
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Returns the string representation of the provided data

  ### Notes

  Most objects have a `.String` method that should return a similar result to
  the `str()` function.

  ### See also

  - [serialize]({{< ref "/vql_reference/other/serialize/" >}}): Encode an
    object as a string.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/ints.go#L126" source_label="vql/functions/ints.go:126" >}}

Arg | Description | Type
----|-------------|-----
str|The string to normalize|Any (required)
### Description

Returns the string representation of the provided data

### Notes

Most objects have a `.String` method that should return a similar result to
the `str()` function.

### See also

- [serialize]({{< ref "/vql_reference/other/serialize/" >}}): Encode an
  object as a string.


