---
title: artifact_set
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Sets an artifact into the global repository.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/repository.go#L184" source_label="vql/server/repository.go:184" >}}

**Required permissions:** `ARTIFACT_WRITER`, `SERVER_ARTIFACT_WRITER`

Arg | Description | Type
----|-------------|-----
definition|Artifact definition in YAML|string
prefix|Optional name prefix (deprecated ignored)|string
tags|Optional tags to attach to the artifact.|list of string
repository|Add the artifact to this repository, if not set, we add the artifact to the global repository.|string
### Description

Sets an artifact into the global repository.

