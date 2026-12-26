---
title: raw_ntfs
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access the NTFS filesystem inside an image by parsing NTFS.

  This accessor is designed to operate on images directly. It requires a
  delegate accessor to get the raw image and will open files using the
  NTFS full path rooted at the top of the filesystem.

  ### Example

  The following query will open the $MFT file from the raw image file
  that will be accessed using the file accessor.

  ```vql
  SELECT * FROM parse_mft(
    filename=pathspec(
      Path="$MFT",
      DelegateAccessor="file",
      DelegatePath='ntfs.dd'),
    accessor="raw_ntfs")
  ```

  Note that this accessor is different than the standard `ntfs`
  accessor which attempts to emulate the simpler `file`
  accessor. This is so the paths can be easily interchanged between
  `file` and `ntfs`.

  The `ntfs` accessor automatically calculates the raw device needed
  to open the ntfs partition. The following queries are equivalent:

  ```
  SELECT * FROM parse_mft(
    filename=pathspec(
      Path="$MFT",
      DelegateAccessor="raw_file",
      DelegatePath='''\\.\C:'''),
    accessor="raw_ntfs")

  SELECT * FROM parse_mft(
    filename='''\\.\C:\$MFT''',
    accessor="ntfs")
  ```

  The `raw_ntfs` accessor is available in all supported platforms
  (i.e. not only Windows) and uses the same filesystem parser as the
  `ntfs` accessor. You can use this in conjunction with the
  `remap()` function to analyze raw NTFS volumes on any supported
  platform.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/ntfs/ntfs_accessor.go#L156" source_label="accessors/ntfs/ntfs_accessor.go:156" >}}

### Description

Access the NTFS filesystem inside an image by parsing NTFS.

This accessor is designed to operate on images directly. It requires a
delegate accessor to get the raw image and will open files using the
NTFS full path rooted at the top of the filesystem.

### Example

The following query will open the $MFT file from the raw image file
that will be accessed using the file accessor.

```vql
SELECT * FROM parse_mft(
  filename=pathspec(
    Path="$MFT",
    DelegateAccessor="file",
    DelegatePath='ntfs.dd'),
  accessor="raw_ntfs")
```

Note that this accessor is different than the standard `ntfs`
accessor which attempts to emulate the simpler `file`
accessor. This is so the paths can be easily interchanged between
`file` and `ntfs`.

The `ntfs` accessor automatically calculates the raw device needed
to open the ntfs partition. The following queries are equivalent:

```
SELECT * FROM parse_mft(
  filename=pathspec(
    Path="$MFT",
    DelegateAccessor="raw_file",
    DelegatePath='''\\.\C:'''),
  accessor="raw_ntfs")

SELECT * FROM parse_mft(
  filename='''\\.\C:\$MFT''',
  accessor="ntfs")
```

The `raw_ntfs` accessor is available in all supported platforms
(i.e. not only Windows) and uses the same filesystem parser as the
`ntfs` accessor. You can use this in conjunction with the
`remap()` function to analyze raw NTFS volumes on any supported
platform.


