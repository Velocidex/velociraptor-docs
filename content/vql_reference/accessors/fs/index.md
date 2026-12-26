---
title: fs
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Provide access to the server's filestore and datastore.

  Many VQL plugins produce references to files stored on the
  server. This accessor can be used to open those files and read
  them. Typically references to filestore or datastore files have
  the "fs:" or "ds:" prefix.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/file_store/accessor.go#L86" source_label="accessors/file_store/accessor.go:86" >}}

**Required permissions:** `READ_RESULTS`

### Description

Provide access to the server's filestore and datastore.

Many VQL plugins produce references to files stored on the
server. This accessor can be used to open those files and read
them. Typically references to filestore or datastore files have
the "fs:" or "ds:" prefix.


