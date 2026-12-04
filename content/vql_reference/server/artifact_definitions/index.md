---
title: artifact_definitions
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Dump artifact definitions from the internal repository.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/repository.go#L402" source_label="vql/server/repository.go:402" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
names|Artifact definitions to dump|list of string
deps|If true includes all dependencies as well.|bool
sanitize|If true we remove extra metadata.|bool
### Description

Dump artifact definitions from the internal repository.

