---
title: max
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Finds the largest item in the aggregate.

  It is only meaningful in a group by query.

  ### Example

  The following query lists all the processes and shows the largest
  bash pid of all bash processes.

  ```vql
  SELECT Name, max(items=Pid) as LargestPid from pslist() Where Name =~ 'bash' group by Name
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/functions/aggregates.go#L265" source_label="functions/aggregates.go:265" >}}

Arg | Description | Type
----|-------------|-----
item||LazyExpr (required)
### Description

Finds the largest item in the aggregate.

It is only meaningful in a group by query.

### Example

The following query lists all the processes and shows the largest
bash pid of all bash processes.

```vql
SELECT Name, max(items=Pid) as LargestPid from pslist() Where Name =~ 'bash' group by Name
```


