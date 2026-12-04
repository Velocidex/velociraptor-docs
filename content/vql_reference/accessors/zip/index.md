---
title: zip
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Open a zip file as if it was a directory.

  Filename is a pathspec with a delegate accessor opening the Zip file,
  and the Path representing the file within the zip file.

  ### Example

  ```vql
  SELECT OSPath, Mtime, Size from glob(
     globs='/**/*.txt',
     root=pathspec(DelegateAccessor='file',
       DelegatePath="File.zip",
       Path='/'),
     accessor='zip')
  ```

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/zip/accessor.go#L350" source_label="accessors/zip/accessor.go:350" >}}

### Description

Open a zip file as if it was a directory.

Filename is a pathspec with a delegate accessor opening the Zip file,
and the Path representing the file within the zip file.

### Example

```vql
SELECT OSPath, Mtime, Size from glob(
   globs='/**/*.txt',
   root=pathspec(DelegateAccessor='file',
     DelegatePath="File.zip",
     Path='/'),
   accessor='zip')
```


