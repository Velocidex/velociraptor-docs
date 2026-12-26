---
title: scope
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Present the content of a scope variable as a file.

  Similar to the `data` accessor, this makes a string appears as the
  file contents. However, instead of the filename itself containing
  the file content, the filename refers to the name of a variable in
  the current scope that contains the data.

  This is useful when the binary data is not unicode safe and can
  not be properly represented by JSON. Sometimes the filename is
  echoed in various log messages and with the `data` accessor this
  will echo some binary data into the logs.

  ### Example

  ```vql
  LET MyData <= "This is a test string"

  SELECT read_file(accessor="scope", filename="MyData") FROM scope()
  ```

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/data/scope.go#L23" source_label="accessors/data/scope.go:23" >}}

### Description

Present the content of a scope variable as a file.

Similar to the `data` accessor, this makes a string appears as the
file contents. However, instead of the filename itself containing
the file content, the filename refers to the name of a variable in
the current scope that contains the data.

This is useful when the binary data is not unicode safe and can
not be properly represented by JSON. Sometimes the filename is
echoed in various log messages and with the `data` accessor this
will echo some binary data into the logs.

### Example

```vql
LET MyData <= "This is a test string"

SELECT read_file(accessor="scope", filename="MyData") FROM scope()
```


