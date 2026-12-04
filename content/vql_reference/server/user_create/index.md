---
title: user_create
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Creates a new user from the server, or updates their permissions or reset their password.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/create.go#L122" source_label="vql/server/users/create.go:122" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
user|The user to create or update.|string (required)
roles|List of roles to give the user.|list of string (required)
password|A password to set for the user (If not using SSO this might be needed).|string
sub|A sub value for OIDC pinning.|string
orgs|One or more org IDs to grant access to. If empty we use the current org.|list of string
### Description

Creates a new user from the server, or updates their permissions or reset their password.

