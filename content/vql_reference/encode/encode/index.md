---
title: encode
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Encode an object as a string.

  This function is an alias to `serialize()`

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/encode.go#L169" source_label="vql/functions/encode.go:169" >}}

Arg | Description | Type
----|-------------|-----
string|The item to encode|Any (required)
type|Encoding format (csv,json,yaml,hex,base64)|string (required)
### Description

Encode an object as a string.

This function is an alias to `serialize()`


