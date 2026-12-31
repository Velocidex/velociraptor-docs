---
title: ext4
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access files by parsing the raw ext4 filesystems.

  This accessor is designed to operate on a live system. It
  automatically enumerates the mount points and attaches a raw ext4
  mount to each mounted device.

  Users can use the same path as is presented on the real system, but
  the raw ext4 partitions will be parsed instead.

  This accessor is only available under linux.

  ### Example

  ```vql
  SELECT *
  FROM glob(globs='/boot/*', accessor="ext4")
  ```

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="linux|Linux (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/ext4/ext4_accessor_linux.go#L97" source_label="accessors/ext4/ext4_accessor_linux.go:97" >}}

### Description

Access files by parsing the raw ext4 filesystems.

This accessor is designed to operate on a live system. It
automatically enumerates the mount points and attaches a raw ext4
mount to each mounted device.

Users can use the same path as is presented on the real system, but
the raw ext4 partitions will be parsed instead.

This accessor is only available under linux.

### Example

```vql
SELECT *
FROM glob(globs='/boot/*', accessor="ext4")
```


