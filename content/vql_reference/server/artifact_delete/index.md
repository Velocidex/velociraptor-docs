---
title: artifact_delete
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Deletes an artifact from the global repository.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/repository.go#L270" source_label="vql/server/repository.go:270" >}}

**Required permissions:** `ARTIFACT_WRITER`, `SERVER_ARTIFACT_WRITER`

Arg | Description | Type
----|-------------|-----
name|The Artifact to delete|string
### Description

Deletes an artifact from the global repository.

