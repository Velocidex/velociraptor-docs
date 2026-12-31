---
title: gui_users
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Retrieve the list of users on the server.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/users.go#L97" source_label="vql/server/users/users.go:97" >}}

Arg | Description | Type
----|-------------|-----
all_orgs|If set we enumerate permission for all orgs, otherwise just for this org.|bool
### Description

Retrieve the list of users on the server.


