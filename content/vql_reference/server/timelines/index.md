---
title: timelines
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  List all timelines in a notebook
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/timelines/reader.go#L205" source_label="vql/server/timelines/reader.go:205" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
notebook_id|The notebook ID the timeline is stored in.|string
### Description

List all timelines in a notebook

