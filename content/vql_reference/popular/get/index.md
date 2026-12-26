---
title: get
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Gets the member field from the item.

  This is useful to index an item from an array.

  ### Example

  ```vql
  select get(item=[dict(foo=3), 2, 3, 4], member='0.foo') AS Foo from scope()
  ```
  ```json
  [
    {
      "Foo": 3
    }
  ]
  ```

  ### Notes

  Using the member parameter you can index inside a nested dictionary using
  dots to separate the layers.

  If you need to access a field with dots in its name, you can use the field
  parameter which simply fetches the named field.

  If the item parameter is not specified we use the scope. Basically
  `get(item=scope(), field=fieldname)` is same as `get(field=fieldname)`.

  ### See also

  - [set]({{< ref "/vql_reference/popular/set/" >}}): Sets the member field of
  the item.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/functions.go#L401" source_label="vql/functions/functions.go:401" >}}

Arg | Description | Type
----|-------------|-----
item||Any
member||string
field||Any
default||Any
### Description

Gets the member field from the item.

This is useful to index an item from an array.

### Example

```vql
select get(item=[dict(foo=3), 2, 3, 4], member='0.foo') AS Foo from scope()
```
```json
[
  {
    "Foo": 3
  }
]
```

### Notes

Using the member parameter you can index inside a nested dictionary using
dots to separate the layers.

If you need to access a field with dots in its name, you can use the field
parameter which simply fetches the named field.

If the item parameter is not specified we use the scope. Basically
`get(item=scope(), field=fieldname)` is same as `get(field=fieldname)`.

### See also

- [set]({{< ref "/vql_reference/popular/set/" >}}): Sets the member field of
the item.


