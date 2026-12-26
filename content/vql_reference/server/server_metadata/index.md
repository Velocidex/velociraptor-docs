---
title: server_metadata
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Returns server metadata from the datastore. Server metadata is a
  set of free form key/value data

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/clients/metadata.go#L224" source_label="vql/server/clients/metadata.go:224" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
metadata|A dict containing metadata. If not specified we use kwargs.|ordereddict.Dict
`**`|Free Form Args|
### Description

Returns server metadata from the datastore. Server metadata is a
set of free form key/value data


