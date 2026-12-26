---
title: offset
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Allow reading another file from a specific offset.

  The filename is taken as an offset into the delegate.

  ### Example

  ```vql
  SELECT read_file(accessor="offset", filename=pathspec(
  DelegateAccessor="data",
  DelegatePath="Hello world",
  Path="/6"))
  FROM scope()

  -> "world"
  ```

  This accessor is useful in cases where we need to rebase the zero
  offset into the file. For example when reading a filesystem
  partition from an image.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" >}}

### Description

Allow reading another file from a specific offset.

The filename is taken as an offset into the delegate.

### Example

```vql
SELECT read_file(accessor="offset", filename=pathspec(
DelegateAccessor="data",
DelegatePath="Hello world",
Path="/6"))
FROM scope()

-> "world"
```

This accessor is useful in cases where we need to rebase the zero
offset into the file. For example when reading a filesystem
partition from an image.


