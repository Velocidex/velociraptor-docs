---
title: timeline_delete
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Delete a super timeline.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/timelines/delete.go#L100" source_label="vql/server/timelines/delete.go:100" >}}

**Required permissions:** `NOTEBOOK_EDITOR`

Arg | Description | Type
----|-------------|-----
timeline|Supertimeline to delete.|string (required)
notebook_id|The notebook ID the timeline is stored in.|string
name|Name/Id of child timeline to delete. If not specified deletes the entire timeline|string
### Description

Delete a super timeline.

