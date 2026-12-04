---
title: fs_sparse
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Provide access to the server's filestore and datastore.

  This accessor expands sparse files. Reading from a sparse region
  will result in zeros being returned.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/file_store/accessor.go#L62" source_label="accessors/file_store/accessor.go:62" >}}

**Required permissions:** `READ_RESULTS`

### Description

Provide access to the server's filestore and datastore.

This accessor expands sparse files. Reading from a sparse region
will result in zeros being returned.


