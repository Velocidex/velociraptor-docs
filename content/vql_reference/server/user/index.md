---
title: user
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Retrieves information about the Velociraptor user.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/get.go#L70" source_label="vql/server/users/get.go:70" >}}

Arg | Description | Type
----|-------------|-----
user|The user to create or update.|string (required)
org|The org under which we query the user's ACL.|string
### Description

Retrieves information about the Velociraptor user.

