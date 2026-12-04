---
title: utf16_encode
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Encode a string to utf16 bytes.

  ### Example

  ```vql
  utf16_encode(string="ABCD") -> "A\u0000B\u0000C\u0000D\u0000"
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/functions.go#L383" source_label="vql/functions/functions.go:383" >}}

Arg | Description | Type
----|-------------|-----
string|A string to decode|string (required)
### Description

Encode a string to utf16 bytes.

### Example

```vql
utf16_encode(string="ABCD") -> "A\u0000B\u0000C\u0000D\u0000"
```


