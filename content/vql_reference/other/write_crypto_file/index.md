---
title: write_crypto_file
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Write a query into an encrypted local storage file.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/crypto/writer.go#L155" source_label="vql/server/crypto/writer.go:155" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
filename|Path to the file to write|OSPath (required)
query|query to write into the file.|StoredQuery (required)
max_wait|How often to flush the file (default 60 sec).|uint64
max_rows|How many rows to buffer before writing (default 1000).|uint64
max_size|When the file grows to this size, truncate it (default 1Gb).|uint64
### Description

Write a query into an encrypted local storage file.

