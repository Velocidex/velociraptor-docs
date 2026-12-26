---
title: user_messages
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Emit the user's console messages.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/message.go#L175" source_label="vql/server/users/message.go:175" >}}

Arg | Description | Type
----|-------------|-----
clear|If set also clear messages.|bool
user|If set we read another user's messages (must be admin).|string
### Description

Emit the user's console messages.

