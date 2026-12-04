---
title: user_grant
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Grants the user the specified roles.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/grant.go#L98" source_label="vql/server/users/grant.go:98" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
user|The user to create or update.|string (required)
roles|List of roles to give the user.|list of string
orgs|One or more org IDs to grant access to. If not specified we use current org|list of string
policy|A dict of permissions to set (e.g. as obtained from the gui_users() function).|ordereddict.Dict
### Description

Grants the user the specified roles.

