---
title: netcat
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Make a tcp connection and read data from a socket.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/networking/netcat.go#L150" source_label="vql/networking/netcat.go:150" >}}

**Required permissions:** `NETWORK`

Arg | Description | Type
----|-------------|-----
address|The address to connect to (can be a file in case of a unix domain socket)|string (required)
type|Can be tcp or unix (default TCP)|string
send|Data to send before reading|string
sep|The separator that will be used to split (default - line feed)|string
chunk_size|Read input with this chunk size (default 64kb)|int
retry|Seconds to wait before retry - default 0 - do not retry|int
### Description

Make a tcp connection and read data from a socket.

