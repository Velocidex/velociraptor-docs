---
title: fat
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access the FAT filesystem inside an image by parsing FAT.

  This accessor is designed to operate on images directly. It requires a
  delegate accessor to get the raw image and will open files using the
  FAT full path rooted at the top of the filesystem.

  ### Example

  The following query will glob all the files under the directory 'a'
  inside a FAT image file

  ```vql
  SELECT *
  FROM glob(globs='/**',
    accessor="fat",
    root=pathspec(
      Path="a",
      DelegateAccessor="file",
      DelegatePath='fat.dd'))
  ```

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/fat/fat_accessor.go#L118" source_label="accessors/fat/fat_accessor.go:118" >}}

### Description

Access the FAT filesystem inside an image by parsing FAT.

This accessor is designed to operate on images directly. It requires a
delegate accessor to get the raw image and will open files using the
FAT full path rooted at the top of the filesystem.

### Example

The following query will glob all the files under the directory 'a'
inside a FAT image file

```vql
SELECT *
FROM glob(globs='/**',
  accessor="fat",
  root=pathspec(
    Path="a",
    DelegateAccessor="file",
    DelegatePath='fat.dd'))
```


