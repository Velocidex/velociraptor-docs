---
title: basename
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Return the basename of the path.

  ### Example

  ```vql
  basename(path="/foo/bar") -> "bar"
  ```

  ### See also

  - [dirname]({{< ref "/vql_reference/other/dirname/" >}})

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/paths.go#L100" source_label="vql/functions/paths.go:100" >}}

Arg | Description | Type
----|-------------|-----
path|Extract directory name of path|Any (required)
sep|Separator to use (default /)|string
path_type|Type of path (e.g. windows, linux)|string
### Description

Return the basename of the path.

### Example

```vql
basename(path="/foo/bar") -> "bar"
```

### See also

- [dirname]({{< ref "/vql_reference/other/dirname/" >}})


