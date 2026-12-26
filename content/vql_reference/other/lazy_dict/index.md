---
title: lazy_dict
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Construct a dict from arbitrary keyword args - does not materialize args so it is suitable for building args via `**` expansion.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/dict.go#L128" source_label="vql/functions/dict.go:128" >}}

### Description

Construct a dict from arbitrary keyword args - does not materialize args so it is suitable for building args via `**` expansion.

