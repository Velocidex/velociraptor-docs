---
title: hunts
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Retrieve the list of hunts.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/hunts/hunts.go#L139" source_label="vql/server/hunts/hunts.go:139" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
hunt_id|A hunt id to read, if not specified we list all of them.|string
summary|If specified we fetch just the basic summary of the flow. This is a bit faster.|bool
### Description

Retrieve the list of hunts.


