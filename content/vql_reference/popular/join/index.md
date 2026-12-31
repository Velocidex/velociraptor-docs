---
title: join
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Join all the args on a separator.

  Joins the array into a string separated by the sep character.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/lists.go#L110" source_label="vql/functions/lists.go:110" >}}

Arg | Description | Type
----|-------------|-----
array|The array to join|list of string (required)
sep|The separator. Defaults to an empty string if not explicitly set|string
### Description

Join all the args on a separator.

Joins the array into a string separated by the sep character.


