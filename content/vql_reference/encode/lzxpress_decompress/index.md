---
title: lzxpress_decompress
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Decompress an lzxpress blob.

  This function is most useful when decoding prefetch files.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/lzxpress.go#L50" source_label="vql/parsers/lzxpress.go:50" >}}

Arg | Description | Type
----|-------------|-----
data|The lzxpress stream (bytes)|string (required)
size|The uncompressed size|uint64
### Description

Decompress an lzxpress blob.

This function is most useful when decoding prefetch files.


