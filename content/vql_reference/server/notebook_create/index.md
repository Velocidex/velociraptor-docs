---
title: notebook_create
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Create a new notebook.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/notebooks/create.go#L115" source_label="vql/server/notebooks/create.go:115" >}}

**Required permissions:** `NOTEBOOK_EDITOR`

Arg | Description | Type
----|-------------|-----
name|The name of the notebook|string
description|The description of the notebook|string
collaborators|A list of users to share the notebook with.|list of string
public|If set the notebook will be public.|bool
artifacts|A list of NOTEBOOK artifacts to create the notebook with (Notebooks.Default)|list of string
env|An environment to initialize the notebook with|ordereddict.Dict
### Description

Create a new notebook.

