---
title: unhex
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Apply hex decoding to the string.

  A hex encoded string consists of two hex digits per byte -
  therefore valid hex encoded strings have an even length.

  For example: "01230F0a"

  Note: If you need to encode a string as hex encoded string you can
  use the format function:

  ```vql
  format(format="%02x", args="Hello") -> "48656c6c6f"
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/unhex.go#L44" source_label="vql/functions/unhex.go:44" >}}

Arg | Description | Type
----|-------------|-----
string|Hex string to decode|string
### Description

Apply hex decoding to the string.

A hex encoded string consists of two hex digits per byte -
therefore valid hex encoded strings have an even length.

For example: "01230F0a"

Note: If you need to encode a string as hex encoded string you can
use the format function:

```vql
format(format="%02x", args="Hello") -> "48656c6c6f"
```


