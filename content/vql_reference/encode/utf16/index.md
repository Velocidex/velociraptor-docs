---
title: utf16
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse input from utf16.

  ### Example

  ```vql
  utf16(string='A\x00B\x00C\x00D\x00') -> "ABCD"
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/functions.go#L348" source_label="vql/functions/functions.go:348" >}}

Arg | Description | Type
----|-------------|-----
string|A string to decode|string (required)
### Description

Parse input from utf16.

### Example

```vql
utf16(string='A\x00B\x00C\x00D\x00') -> "ABCD"
```


