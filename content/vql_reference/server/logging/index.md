---
title: logging
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Watch the logs emitted by the server.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/logging.go#L165" source_label="vql/server/logging.go:165" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
component||list of string
prelog||bool
### Description

Watch the logs emitted by the server.

