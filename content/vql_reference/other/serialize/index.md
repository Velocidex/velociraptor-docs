---
title: serialize
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Encode an object as a string.

  Several serialization formats are supported. The default format, if not
  specified, is "json".

  ### Notes

  This function is often useful when you need to pass a data structure to an
  artifact parameter when the parameter expects a specific format. For
  example:

  ```vql
  SELECT * FROM Artifact.Linux.Search.FileFinder(
     SearchFilesGlobTable=serialize(format="csv",item=tlist),...)
  ```

  will pass a list in CSV format to the artifact's
  `SearchFilesGlobTable` parameter.

  ### See also

  - [str]({{< ref "/vql_reference/popular/str/" >}}): Returns the string
    representation of the provided data.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/encode.go#L139" source_label="vql/functions/encode.go:139" >}}

Arg | Description | Type
----|-------------|-----
item|The item to encode|Any (required)
format|Encoding format (csv,json,yaml,hex,base64)|string
### Description

Encode an object as a string.

Several serialization formats are supported. The default format, if not
specified, is "json".

### Notes

This function is often useful when you need to pass a data structure to an
artifact parameter when the parameter expects a specific format. For
example:

```vql
SELECT * FROM Artifact.Linux.Search.FileFinder(
   SearchFilesGlobTable=serialize(format="csv",item=tlist),...)
```

will pass a list in CSV format to the artifact's
`SearchFilesGlobTable` parameter.

### See also

- [str]({{< ref "/vql_reference/popular/str/" >}}): Returns the string
  representation of the provided data.


