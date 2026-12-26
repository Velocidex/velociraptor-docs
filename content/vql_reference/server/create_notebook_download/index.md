---
title: create_notebook_download
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Creates a notebook export zip file.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/notebooks/download.go#L73" source_label="vql/server/notebooks/download.go:73" >}}

**Required permissions:** `PREPARE_RESULTS`

Arg | Description | Type
----|-------------|-----
notebook_id|Notebook ID to export.|string (required)
filename|The name of the export. If not set this will be named according to the notebook id and timestamp|string
### Description

Creates a notebook export zip file.

