---
title: data
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Makes a string appears as an in-memory file.

  This accessor is useful to allow plugins that normally accept files to also
  accept a plain string. VQL contains many plugins that work on files, for
  example `parse_binary()`. It is handy to be able to use all the normal file
  plugins with literal string data - this is what the `data` accessor is for.

  When the `data` accessor is used, it creates an in-memory file with the
  content of the file being the string that is passed as the filename.

  `Path` is taken as a literal string to use as the file's data.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/data/data.go#L36" source_label="accessors/data/data.go:36" >}}

### Description

Makes a string appears as an in-memory file.

This accessor is useful to allow plugins that normally accept files to also
accept a plain string. VQL contains many plugins that work on files, for
example `parse_binary()`. It is handy to be able to use all the normal file
plugins with literal string data - this is what the `data` accessor is for.

When the `data` accessor is used, it creates an in-memory file with the
content of the file being the string that is passed as the filename.

`Path` is taken as a literal string to use as the file's data.


