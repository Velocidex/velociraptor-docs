---
title: notebook_update_cell
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Update a notebook cell.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/notebooks/update.go#L180" source_label="vql/server/notebooks/update.go:180" >}}

**Required permissions:** `NOTEBOOK_EDITOR`

Arg | Description | Type
----|-------------|-----
notebook_id|The id of the notebook to update|string (required)
cell_id|The cell of the notebook to update. If this is empty we add a new cell to the notebook|string
delete|If set the notebook cell is removed from the notebook.|bool
type|Set the type of the cell if needed (markdown or vql).|string
input|The new cell content.|string
output|If this is set, we do not calculate the cell but set this as the rendered output.|string
### Description

Update a notebook cell.

