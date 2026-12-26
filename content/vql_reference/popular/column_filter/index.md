---
title: column_filter
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Select columns from another query using regex.

  Sometimes a query produces a large number of columns or
  unpredictable column names (e.g. the `read_reg_key()` plugin
  produces a column per value name).

  You can use the `column_filter()` plugin to select a subset of the
  columns to include or exclude from an underlying query. For example:

  ```vql
  SELECT * FROM column_filter(
  query={
     SELECT 1 AS A, 2 AS B, 3 AS AB, 4 AS AA
     FROM scope()
  }, include="A", exclude="B")
  ```

  will include columns with the letter A in their name and remove
  columns with the letter B (so it will have A and AA above).

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/common/columns.go#L138" source_label="vql/common/columns.go:138" >}}

Arg | Description | Type
----|-------------|-----
query|This query will be run to produce the columns.|StoredQuery (required)
exclude|One of more regular expressions that will exclude columns.|list of string
include|One of more regular expressions that will include columns.|list of string
### Description

Select columns from another query using regex.

Sometimes a query produces a large number of columns or
unpredictable column names (e.g. the `read_reg_key()` plugin
produces a column per value name).

You can use the `column_filter()` plugin to select a subset of the
columns to include or exclude from an underlying query. For example:

```vql
SELECT * FROM column_filter(
query={
   SELECT 1 AS A, 2 AS B, 3 AS AB, 4 AS AA
   FROM scope()
}, include="A", exclude="B")
```

will include columns with the letter A in their name and remove
columns with the letter B (so it will have A and AA above).


