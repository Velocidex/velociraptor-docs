---
title: chain
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Chain the output of several queries into the same table.

  This plugin takes a number of queries and joins their output into
  the same table.

  You can provide the `async=TRUE` parameter to run the queries in
  parallel. This is needed when queries are event queries that never
  terminate. You can use this property to collect the output from
  multiple event plugins into the same artifact output.

  ### Example

  The following returns the rows from the first query then the rows from
  the second query.

  ```vql
  SELECT * FROM chain(
    a={ SELECT ...},
    b={ SELECT ...},
    async=TRUE)
  ```

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/common/chain.go#L25" source_label="vql/common/chain.go:25" >}}

Arg | Description | Type
----|-------------|-----
async|If specified we run all queries asynchronously and combine the output.|bool
`**`|Free Form Args|
### Description

Chain the output of several queries into the same table.

This plugin takes a number of queries and joins their output into
the same table.

You can provide the `async=TRUE` parameter to run the queries in
parallel. This is needed when queries are event queries that never
terminate. You can use this property to collect the output from
multiple event plugins into the same artifact output.

### Example

The following returns the rows from the first query then the rows from
the second query.

```vql
SELECT * FROM chain(
  a={ SELECT ...},
  b={ SELECT ...},
  async=TRUE)
```


