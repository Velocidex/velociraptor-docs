---
title: environ
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  The row returned will have all environment variables as
  columns. If the var parameter is provided, only those variables
  will be provided.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/common/env.go#L84" source_label="vql/common/env.go:84" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
var|Extract the var from the environment.|string (required)
### Description

Get an environment variable.




{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/common/env.go#L161" source_label="vql/common/env.go:161" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
vars|Extract these variables from the environment and return them one per row|list of string
### Description

The row returned will have all environment variables as
columns. If the var parameter is provided, only those variables
will be provided.


