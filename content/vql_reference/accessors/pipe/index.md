---
title: pipe
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Read from a VQL pipe.

  **NOTE: this is not the same as a windows named pipe**.

  A VQL pipe allows data to be generated from a VQL query, as the
  pipe is read, the query proceeds to feed more data to it.

  ### Example

  ```vql
  LET MyPipe = pipe(query={
          SELECT _value FROM range(start=0, end=10, step=1)
  }, sep="\n")

  SELECT read_file(filename="MyPipe", accessor="pipe")
  FROM scope()
  ```

  It is mostly useful for redirecting the output of one query to
  another without using temp files. You probably do not want to use
  it!

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/pipe/pipe.go#L165" source_label="accessors/pipe/pipe.go:165" >}}

### Description

Read from a VQL pipe.

**NOTE: this is not the same as a windows named pipe**.

A VQL pipe allows data to be generated from a VQL query, as the
pipe is read, the query proceeds to feed more data to it.

### Example

```vql
LET MyPipe = pipe(query={
        SELECT _value FROM range(start=0, end=10, step=1)
}, sep="\n")

SELECT read_file(filename="MyPipe", accessor="pipe")
FROM scope()
```

It is mostly useful for redirecting the output of one query to
another without using temp files. You probably do not want to use
it!


