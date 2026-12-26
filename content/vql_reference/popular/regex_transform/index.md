---
title: regex_transform
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Search and replace a string with multiple regex. Note you can use $1
  to replace the capture string.

  ```vql
  SELECT regex_transform(source="Hello world", map=dict(
     `^Hello`="Goodbye",
     `world`="Space"), key="A")
  FROM scope()
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/regexparser.go#L403" source_label="vql/parsers/regexparser.go:403" >}}

Arg | Description | Type
----|-------------|-----
source|The source string to replace.|string (required)
map|A dict with keys reg, values substitutions.|ordereddict.Dict (required)
key|A key for caching|string
### Description

Search and replace a string with multiple regex. Note you can use $1
to replace the capture string.

```vql
SELECT regex_transform(source="Hello world", map=dict(
   `^Hello`="Goodbye",
   `world`="Space"), key="A")
FROM scope()
```


