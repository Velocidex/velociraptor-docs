---
title: scope
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  The scope plugin returns the current scope as a single row.

  The main use for this plugin is as a NOOP plugin in those cases we
  don't want to actually run anything.

  ### Example

  ```vql
  SELECT 1+1 As Two FROM scope()
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/functions/scope.go#L27" source_label="functions/scope.go:27" >}}

### Description

return the scope.



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/plugins/builtins.go#L19" source_label="plugins/builtins.go:19" >}}

### Description

The scope plugin returns the current scope as a single row.

The main use for this plugin is as a NOOP plugin in those cases we
don't want to actually run anything.

### Example

```vql
SELECT 1+1 As Two FROM scope()
```


