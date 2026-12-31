---
title: switch
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Conditional execution of multiple queries in order

  Executes each query in order. If a query returns any rows, those
  are emitted. Any further queries are ignored.

  For example:
  ```vql
  SELECT * FROM switch(a={
    SELECT * FROM First
  }, b={
    SELECT * FROM Second
  })
  ```

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/common/switch.go#L66" source_label="vql/common/switch.go:66" >}}

### Description

Conditional execution of multiple queries in order

Executes each query in order. If a query returns any rows, those
are emitted. Any further queries are ignored.

For example:
```vql
SELECT * FROM switch(a={
  SELECT * FROM First
}, b={
  SELECT * FROM Second
})
```


