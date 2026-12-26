---
title: collector_sparse
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Open a collector zip file as if it was a directory.

  Same as the `collector` accessor but does not expand sparse files.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/collector/collector.go#L483" source_label="accessors/collector/collector.go:483" >}}

### Description

Open a collector zip file as if it was a directory.

Same as the `collector` accessor but does not expand sparse files.


