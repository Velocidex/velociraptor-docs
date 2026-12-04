---
title: secret_add
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Add a new secret
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/secrets/add.go#L75" source_label="vql/server/secrets/add.go:75" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
name|Name of the secret|string (required)
type|Type of the secret|string (required)
secret|A Dict containing key/value pairs for the secret|ordereddict.Dict (required)
### Description

Add a new secret

