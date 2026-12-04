---
title: strip
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Strip prefix and/or suffix from a string

  If neither prefix nor suffix are provided, leading and trailing
  whitespace is stripped.

  ### Examples

  ```vql
  strip(string=">>  lorem ipsum  <<", prefix=">>", suffix="<<") -> "  lorem ipsum  "
  ```

  ```vql
  strip(string="   lorem ipsum   ") -> "lorem ipsum"
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/strings.go#L72" source_label="vql/functions/strings.go:72" >}}

Arg | Description | Type
----|-------------|-----
string|The string to strip|string (required)
prefix|The prefix to strip|string
suffix|The suffix to strip|string
### Description

Strip prefix and/or suffix from a string

If neither prefix nor suffix are provided, leading and trailing
whitespace is stripped.

### Examples

```vql
strip(string=">>  lorem ipsum  <<", prefix=">>", suffix="<<") -> "  lorem ipsum  "
```

```vql
strip(string="   lorem ipsum   ") -> "lorem ipsum"
```


