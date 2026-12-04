---
title: file_links
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access the filesystem using the OS APIs.

  Note: Take care with this accessor because there may be circular
  links. In particular this is dangerous on Linux when accidentally
  entering the `/proc` part of the filesystem because it contains
  circular links to everywhere.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="windows|Windows (32-bit, x86_64)" >}}

**Required permissions:** `FILESYSTEM_READ`

### Description

Access the filesystem using the OS APIs.

Note: Take care with this accessor because there may be circular
links. In particular this is dangerous on Linux when accidentally
entering the `/proc` part of the filesystem because it contains
circular links to everywhere.


