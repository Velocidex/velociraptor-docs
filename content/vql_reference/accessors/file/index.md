---
title: file
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access files using the operating system's API.

  Does not allow access to raw devices.

  ### Notes

  This accessor does not follow symbolic links on `Windows` or
  `Linux` in order to avoid being trapped by cycles. This means that
  on some Linux systems you will find `/usr/bin/ls` instead of
  `/bin/ls` since `/bin` is a symlink to `/usr/bin/`

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/file/accessor_common.go#L196" source_label="accessors/file/accessor_common.go:196" >}}

**Required permissions:** `FILESYSTEM_READ`

### Description

Access files using the operating system's API.

Does not allow access to raw devices.

### Notes

This accessor does not follow symbolic links on `Windows` or
`Linux` in order to avoid being trapped by cycles. This means that
on some Linux systems you will find `/usr/bin/ls` instead of
`/bin/ls` since `/bin` is a symlink to `/usr/bin/`


