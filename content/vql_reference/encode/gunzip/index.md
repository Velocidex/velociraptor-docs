---
title: gunzip
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Uncompress a gzip-compressed block of data.

  ### Example

  ```vql
  gunzip(string=base64decode(string="H4sIAAAAAAACA3N0pC4AAKAb0QxQAAAA")) -> "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/gunzip.go#L82" source_label="vql/functions/gunzip.go:82" >}}

Arg | Description | Type
----|-------------|-----
string|Data to apply Gunzip|string (required)
max_bytes|Maximum length of bytes to read into memory|int64
### Description

Uncompress a gzip-compressed block of data.

### Example

```vql
gunzip(string=base64decode(string="H4sIAAAAAAACA3N0pC4AAKAb0QxQAAAA")) -> "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA"
```


