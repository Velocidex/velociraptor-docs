---
title: brotli_decompress
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Decompress a brotli compressed block of data.

  Browsers store HTTP responses as they were received, so cached
  bodies served with `Content-Encoding: br` need to be decompressed
  before they can be read.

  Returns NULL if the data can not be decompressed.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/decompress.go#L93" source_label="vql/functions/decompress.go:93" >}}

Arg | Description | Type
----|-------------|-----
string|Data to decompress|string (required)
max_bytes|Maximum length of bytes to read into memory|int64
### Description

Decompress a brotli compressed block of data.

Browsers store HTTP responses as they were received, so cached
bodies served with `Content-Encoding: br` need to be decompressed
before they can be read.

Returns NULL if the data can not be decompressed.


