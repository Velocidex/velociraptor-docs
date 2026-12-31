---
title: hunt_estimate
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Count the clients a hunt with these conditions would schedule on.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/hunts/estimate.go#L91" source_label="vql/server/hunts/estimate.go:91" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
include_labels|If specified only include these labels|list of string
exclude_labels|If specified exclude these labels|list of string
os|If specified target this OS|string
hostname_regex|If specified only include clients with a hostname or FQDN that matches this regex|string
metadata|If specified only include clients whose metadata matches each key's regex (or every regex in a list)|ordereddict.Dict
last_active|If specified only count clients seen within this many seconds|uint64
### Description

Count the clients a hunt with these conditions would schedule on.

