---
title: backup_restore
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Restore state from a backup file.

  Note that the backups file can only reside in the file store under
  the `<filestor>/backups` directory.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/backup.go#L198" source_label="vql/server/backup.go:198" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
name|The name of the backup file.|string (required)
prefix|Restore the backup from under this prefix in the zip file (defaults to org id).|string
providers|If provided only restore providers matching this regex.|string
### Description

Restore state from a backup file.

Note that the backups file can only reside in the file store under
the `<filestor>/backups` directory.


