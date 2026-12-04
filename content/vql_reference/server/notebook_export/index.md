---
title: notebook_export
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Exports a notebook to a zip file or HTML.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/notebooks/export.go#L122" source_label="vql/server/notebooks/export.go:122" >}}

**Required permissions:** `PREPARE_RESULTS`

Arg | Description | Type
----|-------------|-----
notebook_id|The id of the notebook to export|string (required)
filename|The name of the export. If not set this will be named according to the notebook id and timestamp|string
type|Set the type of the export (html or zip).|string
### Description

Exports a notebook to a zip file or HTML.

