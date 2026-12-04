---
title: parse_mft
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Scan the $MFT from an NTFS volume.

  This plugin expect an $MFT file to operate on. For example, it is
  commonly used with the 'ntfs' accessor which opens the local raw
  device to provide access to the $MFT

  ```vql
  SELECT * FROM parse_mft(filename="C:/$MFT", accessor="ntfs")
  ```

  For parsing from an image file, you can extract the $MFT file
  using the raw_ntfs accessor (which operates on images).

  ```vql
  SELECT * FROM parse_mft(
       filename=pathspec(
         Path="$MFT",
         DelegateAccessor="file",
         DelegatePath='ntfs_image.dd'),
       accessor="raw_ntfs")
  ```

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/ntfs.go#L282" source_label="vql/parsers/ntfs.go:282" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|The MFT file.|OSPath (required)
accessor|The accessor to use.|string
prefix|If specified we prefix all paths with this path.|OSPath
start|The first entry to scan.|int64
### Description

Scan the $MFT from an NTFS volume.

This plugin expect an $MFT file to operate on. For example, it is
commonly used with the 'ntfs' accessor which opens the local raw
device to provide access to the $MFT

```vql
SELECT * FROM parse_mft(filename="C:/$MFT", accessor="ntfs")
```

For parsing from an image file, you can extract the $MFT file
using the raw_ntfs accessor (which operates on images).

```vql
SELECT * FROM parse_mft(
     filename=pathspec(
       Path="$MFT",
       DelegateAccessor="file",
       DelegatePath='ntfs_image.dd'),
     accessor="raw_ntfs")
```


