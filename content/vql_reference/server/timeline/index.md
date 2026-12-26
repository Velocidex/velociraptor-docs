---
title: timeline
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Read a timeline. You can create a timeline with the timeline_add() function
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/timelines/reader.go#L118" source_label="vql/server/timelines/reader.go:118" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
timeline|Name of the timeline to read|string (required)
components|List of child components to include|list of string
skip|List of child components to skip|list of string
start|First timestamp to fetch|Any
notebook_id|The notebook ID the timeline is stored in.|string
### Description

Read a timeline. You can create a timeline with the timeline_add() function

