---
title: user_message
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Send the user a message which will appear in the user notification view.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/message.go#L76" source_label="vql/server/users/message.go:76" >}}

Arg | Description | Type
----|-------------|-----
user|The user to create or update.|string (required)
message|The message to deliver to the user.|ordereddict.Dict
`**`|Free Form Args|
### Description

Send the user a message which will appear in the user notification view.

