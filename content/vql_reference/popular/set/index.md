---
title: set
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Sets the member field of the item.

  If item is omitted sets the scope.

  ### See also

  - [get]({{< ref "/vql_reference/popular/get/" >}}): Gets the member field from the item.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/functions.go#L470" source_label="vql/functions/functions.go:470" >}}

Arg | Description | Type
----|-------------|-----
item|A dict to set|Any (required)
field|The field to set|string (required)
value||Any (required)
### Description

Sets the member field of the item.

If item is omitted sets the scope.

### See also

- [get]({{< ref "/vql_reference/popular/get/" >}}): Gets the member field from the item.


