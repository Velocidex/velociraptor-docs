---
title: vhdx
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Allow reading a VHDX file.

  This accessor allows access to the content of VHDX files. Note that usually
  VHDX files are disk images with a partition table and an NTFS volume. You
  will usually need to wrap this accessor with a suitable Offset (to account
  for the partition) and parse it with the "raw_ntfs" accessor.

  ### Example

  ```vql
  SELECT OSPath.Path AS OSPath, Size, Mode.String
  FROM glob(
     globs="*", accessor="raw_ntfs", root=pathspec(
       Path="/",
       DelegateAccessor="offset",
       DelegatePath=pathspec(
         Path="/65536",
         DelegateAccessor="vhdx",
         DelegatePath="/tmp/test.vhdx")))
  ```


build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" >}}

### Description

Allow reading a VHDX file.

This accessor allows access to the content of VHDX files. Note that usually
VHDX files are disk images with a partition table and an NTFS volume. You
will usually need to wrap this accessor with a suitable Offset (to account
for the partition) and parse it with the "raw_ntfs" accessor.

### Example

```vql
SELECT OSPath.Path AS OSPath, Size, Mode.String
FROM glob(
   globs="*", accessor="raw_ntfs", root=pathspec(
     Path="/",
     DelegateAccessor="offset",
     DelegatePath=pathspec(
       Path="/65536",
       DelegateAccessor="vhdx",
       DelegatePath="/tmp/test.vhdx")))
```



