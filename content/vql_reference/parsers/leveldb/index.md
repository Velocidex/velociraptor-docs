---
title: leveldb
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse records from a LevelDB store directory or single table/WAL file. Emits Live, Deleted, Superseded, Orphaned, Indeterminate, or Unclassified records; set active_only=TRUE (Live and Indeterminate) or filter with WHERE Status = Live for active entries.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/leveldb.go#L171" source_label="vql/parsers/leveldb.go:171" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
file|The path to the LevelDB store directory or single table/WAL file.|OSPath (required)
accessor|The accessor to use.|string
active_only|Emit only active records (Status Live or Indeterminate) before applying max_records.|bool
raw|Emit physical records in a single pass without MANIFEST or sequence reconciliation.|bool
skip_orphans|Skip unreferenced .ldb/.sst/.log files not listed in the active MANIFEST.|bool
skip_checksums|Skip CRC32C verification on WAL frames and SSTable blocks.|bool
max_records|Maximum number of records to emit (0 means unlimited).|uint64
### Description

Parse records from a LevelDB store directory or single table/WAL file. Emits Live, Deleted, Superseded, Orphaned, Indeterminate, or Unclassified records; set active_only=TRUE (Live and Indeterminate) or filter with WHERE Status = Live for active entries.

