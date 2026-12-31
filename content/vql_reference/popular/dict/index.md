---
title: dict
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Construct a dict from arbitrary keyword args.

  This function creates a dictionary (a key/value map). NOTE: In VQL
  dictionaries always have string keys. Sometimes key names contain
  special characters like dots etc, in that case you can use
  backticks to escape the name. For example:

  ```vql
  SELECT dict(Foo="Bar", `Name.With.Dots`="Baz")
  FROM scope()
  ```

  See the `to_dict()` function to create dicts from a query with
  unpredictable key names.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/dict.go#L111" source_label="vql/functions/dict.go:111" >}}

### Description

Construct a dict from arbitrary keyword args.

This function creates a dictionary (a key/value map). NOTE: In VQL
dictionaries always have string keys. Sometimes key names contain
special characters like dots etc, in that case you can use
backticks to escape the name. For example:

```vql
SELECT dict(Foo="Bar", `Name.With.Dots`="Baz")
FROM scope()
```

See the `to_dict()` function to create dicts from a query with
unpredictable key names.


