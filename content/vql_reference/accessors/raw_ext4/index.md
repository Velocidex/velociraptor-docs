---
title: raw_ext4
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access the Ext4 filesystem inside an image by parsing the image.

  This accessor is designed to operate on images directly. It requires a
  delegate accessor to get the raw image and will open files using the
  FAT full path rooted at the top of the filesystem.

  ### Example

  The following query will glob all the files under the directory 'a'
  inside a Ext4 image file:

  ```vql
  SELECT *
  FROM glob(globs='/**',
    accessor="raw_ext4",
    root=pathspec(
      Path="a",
      DelegateAccessor="file",
      DelegatePath='ext4.dd'))
  ```


build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/ext4/ext4_accessor.go#L89" source_label="accessors/ext4/ext4_accessor.go:89" >}}

### Description

Access the Ext4 filesystem inside an image by parsing the image.

This accessor is designed to operate on images directly. It requires a
delegate accessor to get the raw image and will open files using the
FAT full path rooted at the top of the filesystem.

### Example

The following query will glob all the files under the directory 'a'
inside a Ext4 image file:

```vql
SELECT *
FROM glob(globs='/**',
  accessor="raw_ext4",
  root=pathspec(
    Path="a",
    DelegateAccessor="file",
    DelegatePath='ext4.dd'))
```



