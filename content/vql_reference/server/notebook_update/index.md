---
title: notebook_update
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Update a notebook metadata.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/notebooks/update.go#L299" source_label="vql/server/notebooks/update.go:299" >}}

**Required permissions:** `NOTEBOOK_EDITOR`

Arg | Description | Type
----|-------------|-----
notebook_id|The id of the notebook to update|string (required)
description|The description of the notebook|string
collaborators|A list of users to share the notebook with.|list of string
public|If set the notebook will be public.|bool
attachment|Raw data of an attachment to be added to the notebook|string
attachment_filename|The name of the attachment|string
### Description

Update a notebook metadata.

