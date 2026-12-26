---
title: org_create
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Creates a new organization.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/orgs/create.go#L93" source_label="vql/server/orgs/create.go:93" >}}

**Required permissions:** `ORG_ADMIN`

Arg | Description | Type
----|-------------|-----
name|The name of the org.|string (required)
org_id|An ID for the new org (if not set use a random ID).|string
### Description

Creates a new organization.

