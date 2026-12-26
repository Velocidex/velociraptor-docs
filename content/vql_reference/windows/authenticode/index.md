---
title: authenticode
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parses authenticode information from PE files.

  On windows, the function will also use the windows API to determine
  if the binary is trusted by the system.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/authenticode/authenticode.go#L156" source_label="vql/parsers/authenticode/authenticode.go:156" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
accessor|The accessor to use.|string
filename|The filename to parse.|OSPath (required)
verbose|Set to receive verbose information about all the certs.|bool
### Description

Parses authenticode information from PE files.

On windows, the function will also use the windows API to determine
if the binary is trusted by the system.


