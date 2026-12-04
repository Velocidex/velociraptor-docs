---
title: file_nocase
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access files using the operating system's API.

  On Linux this accessor implements case insensitive comparisons
  over the usual case sensitive filesystem. This is important for
  cases where Windows files are unpacked on a Linux system and you
  are trying to use artifacts written for Windows - they may fail
  due to incorrect casing making it impossible to find the right
  files.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" >}}

**Required permissions:** `FILESYSTEM_READ`

### Description

Access files using the operating system's API.

On Linux this accessor implements case insensitive comparisons
over the usual case sensitive filesystem. This is important for
cases where Windows files are unpacked on a Linux system and you
are trying to use artifacts written for Windows - they may fail
due to incorrect casing making it impossible to find the right
files.


