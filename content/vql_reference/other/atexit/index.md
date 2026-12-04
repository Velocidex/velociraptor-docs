---
title: atexit
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Install a query to run when the query is unwound. This is used to
  clean up when the query ends.

  ### Example

  ```vql
  LET _ <= atexit(query={
    SELECT rm(filename="Foobar.txt") FROM scope()
  })
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/atexit.go#L79" source_label="vql/tools/atexit.go:79" >}}

Arg | Description | Type
----|-------------|-----
query|A VQL Query to parse and execute.|Any (required)
env|A dict of args to insert into the scope.|ordereddict.Dict
timeout|How long to wait for destructors to run (default 60 seconds).|uint64
### Description

Install a query to run when the query is unwound. This is used to
clean up when the query ends.

### Example

```vql
LET _ <= atexit(query={
  SELECT rm(filename="Foobar.txt") FROM scope()
})
```


