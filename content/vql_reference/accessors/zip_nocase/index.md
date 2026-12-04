---
title: zip_nocase
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Open a zip file as if it was a directory.

  Although zip files are case-sensitive, this accessor treats file
  names inside the zip file as case-insensitive. This is useful when
  remapping an offline collector from a Windows system for post
  processing.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" >}}

### Description

Open a zip file as if it was a directory.

Although zip files are case-sensitive, this accessor treats file
names inside the zip file as case-insensitive. This is useful when
remapping an offline collector from a Windows system for post
processing.


