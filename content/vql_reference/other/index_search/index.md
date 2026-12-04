---
title: index_search
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Search a previously created index.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/index/index.go#L358" source_label="vql/tools/index/index.go:358" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
path|The file path to the index to open.|string (required)
search|A Bleve search query. See https://blevesearch.com/docs/Query-String-Query/|string (required)
fields|A list of fields to include from the index.|list of string
sort|The field to sort by (precede with - to sort in descending order).|list of string
start|Row number to start.|uint64
### Description

Search a previously created index.

