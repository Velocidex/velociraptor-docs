---
title: hunt_reindex
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Reindex a hunt.

  This is sometimes necessary if hunt overview stats are
  incorrect. This plugin will walk all hunt flows and re-tally all
  the stats to reset the hunt overview into the correct values.

  On some installations this is a very expensive operation as it
  generates a lot of IO.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/debuggig/hunt_dispatcher.go#L88" source_label="vql/server/debuggig/hunt_dispatcher.go:88" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
hunt_id|The hunt to reindex. If not specified we index all hunts|string
### Description

Reindex a hunt.

This is sometimes necessary if hunt overview stats are
incorrect. This plugin will walk all hunt flows and re-tally all
the stats to reset the hunt overview into the correct values.

On some installations this is a very expensive operation as it
generates a lot of IO.


