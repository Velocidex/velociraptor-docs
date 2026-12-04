---
title: mft
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  The `mft` accessor is used to access arbitrary MFT streams as
  files.

  The filename is taken as an MFT inode number in the form
  `<entry_id>-<stream_type>-<id>`, e.g. `203-128-0`. The first
  component of the file is the device number to open (e.g. `C:`)

  This accessor does not support directories and so can not be used
  in `glob()`

  ### Example

  ```vql
  SELECT upload(accessor="mft", filename="C:/203-128-0")
  FROM scope()
  ```

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/ntfs/mft.go#L50" source_label="accessors/ntfs/mft.go:50" >}}

### Description

The `mft` accessor is used to access arbitrary MFT streams as
files.

The filename is taken as an MFT inode number in the form
`<entry_id>-<stream_type>-<id>`, e.g. `203-128-0`. The first
component of the file is the device number to open (e.g. `C:`)

This accessor does not support directories and so can not be used
in `glob()`

### Example

```vql
SELECT upload(accessor="mft", filename="C:/203-128-0")
FROM scope()
```


