---
title: vmdk
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Allow reading a VMDK file.

  This accessor allows access to the content of VMDK files. Note
  that usually VMDK files are disk images with a partition table and
  an NTFS volume. You will usually need to wrap this accessor with a
  suitable Offset (to account for the partition) and parse it with
  the "raw_ntfs" accessor.

  The VMDK file should be the metadata file (i.e. not the extent
  files).  The extent files are expected to be in the same directory
  as the metadata file and this accessor will open them separately.

  ### Example

  ```vql
  SELECT OSPath.Path AS OSPath, Size, Mode.String
  FROM glob(
    globs="*", accessor="raw_ntfs", root=pathspec(
      Path="/",
      DelegateAccessor="offset",
      DelegatePath=pathspec(
        Path="/65536",
        DelegateAccessor="vmdk",
        DelegatePath="/tmp/test.vmdk")))
  ```


build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" >}}

### Description

Allow reading a VMDK file.

This accessor allows access to the content of VMDK files. Note
that usually VMDK files are disk images with a partition table and
an NTFS volume. You will usually need to wrap this accessor with a
suitable Offset (to account for the partition) and parse it with
the "raw_ntfs" accessor.

The VMDK file should be the metadata file (i.e. not the extent
files).  The extent files are expected to be in the same directory
as the metadata file and this accessor will open them separately.

### Example

```vql
SELECT OSPath.Path AS OSPath, Size, Mode.String
FROM glob(
  globs="*", accessor="raw_ntfs", root=pathspec(
    Path="/",
    DelegateAccessor="offset",
    DelegatePath=pathspec(
      Path="/65536",
      DelegateAccessor="vmdk",
      DelegatePath="/tmp/test.vmdk")))
```



