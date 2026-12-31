---
title: len
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Returns the length of an object.

  For strings, this is the number of bytes.
  For arrays, this is the number of entries.
  For dicts, this is the number of key/value pairs.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/lists.go#L161" source_label="vql/functions/lists.go:161" >}}

Arg | Description | Type
----|-------------|-----
list|A list of items to filter|Any (required)
### Description

Returns the length of an object.

For strings, this is the number of bytes.
For arrays, this is the number of entries.
For dicts, this is the number of key/value pairs.


