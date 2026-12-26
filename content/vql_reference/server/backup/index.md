---
title: backup
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Generates a backup file.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/backup.go#L90" source_label="vql/server/backup.go:90" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
name|The name of the backup file.|string (required)
### Description

Generates a backup file.

