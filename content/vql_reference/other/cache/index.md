---
title: cache
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Creates a cache object.

  A Cache is a data structure which is used to speed up calculating
  data by keeping its value in memory. A cache is essentially a key
  value store - when the key is accessed, the function will be
  calculated producing a value. If the key is accessed again, the
  value is returned from the cache without calculating it again.

  For example consider the following:

  ```vql
  LET get_pid_query(Lpid) =
    SELECT Pid, Ppid, Name FROM pslist(pid=Lpid)

  LET _ <= cache(lambda='x=>get_pid_query(Lpid=x)[0]')

  SELECT cache(key=getpid())
  FROM scope()
  ```

  The cache will ensure that `get_pid_query()` is only called once per
  unique Pid by comparing the key against the internal memory store.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/lru/cache.go#L55" source_label="vql/tools/lru/cache.go:55" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
func|A function to evaluate (deprecated - use a lambda instead)|LazyExpr
lambda|A VQL lambda to evaluate with the key as parameter. e.g.. x=>x+1 |Lambda
name|The global name of this cache (needed when more than one)|string
key|Cache key to use.|Any
period|The latest age of the cache.|int64
filename|Filename for a persistent cache.|OSPath
max_size|Maximum size of the LRU (default 10000).|uint64
### Description

Creates a cache object.

A Cache is a data structure which is used to speed up calculating
data by keeping its value in memory. A cache is essentially a key
value store - when the key is accessed, the function will be
calculated producing a value. If the key is accessed again, the
value is returned from the cache without calculating it again.

For example consider the following:

```vql
LET get_pid_query(Lpid) =
  SELECT Pid, Ppid, Name FROM pslist(pid=Lpid)

LET _ <= cache(lambda='x=>get_pid_query(Lpid=x)[0]')

SELECT cache(key=getpid())
FROM scope()
```

The cache will ensure that `get_pid_query()` is only called once per
unique Pid by comparing the key against the internal memory store.


