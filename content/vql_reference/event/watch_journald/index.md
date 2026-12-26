---
title: watch_journald
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Watch a journald file and stream events from it. 
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/journald/journald.go#L163" source_label="vql/parsers/journald/journald.go:163" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|A list of journal log files to parse.|list of OSPath (required)
accessor|The accessor to use.|string
raw|Emit raw events (not parsed).|bool
### Description

Watch a journald file and stream events from it. 

