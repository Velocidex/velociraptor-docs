---
title: me
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access files bundled inside the Velociraptor binary itself.

  The `me` accessor is used to retrieve files packed inside the
  Velociraptor binary (for example in the offline
  collector). Currently this is similar to the zip accessor but it
  might change in future. Do not use this accessor directly, instead
  use the supported `Generic.Utils.FetchBinary` artifact to retrieve
  packed files.

  This is used for unpacking extra files delivered by the Offline
  Collector and is probably not generally useful.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/zip/me.go#L182" source_label="accessors/zip/me.go:182" >}}

### Description

Access files bundled inside the Velociraptor binary itself.

The `me` accessor is used to retrieve files packed inside the
Velociraptor binary (for example in the offline
collector). Currently this is similar to the zip accessor but it
might change in future. Do not use this accessor directly, instead
use the supported `Generic.Utils.FetchBinary` artifact to retrieve
packed files.

This is used for unpacking extra files delivered by the Offline
Collector and is probably not generally useful.


