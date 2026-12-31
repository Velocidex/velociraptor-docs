---
title: xz_decompress
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Decompress an xz compressed block of data.

  For example, the payload of an RPM package is usually an xz
  compressed cpio archive.

  Returns NULL if the data can not be decompressed.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/decompress.go#L143" source_label="vql/functions/decompress.go:143" >}}

Arg | Description | Type
----|-------------|-----
string|Data to decompress|string (required)
max_bytes|Maximum length of bytes to read into memory|int64
### Description

Decompress an xz compressed block of data.

For example, the payload of an RPM package is usually an xz
compressed cpio archive.

Returns NULL if the data can not be decompressed.


