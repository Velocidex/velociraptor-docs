---
title: whoami
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Returns the username that is running the query.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/whoami.go#L40" source_label="vql/server/users/whoami.go:40" >}}

Arg | Description | Type
----|-------------|-----
original|Report the original username (before impersonation).|bool
### Description

Returns the username that is running the query.

