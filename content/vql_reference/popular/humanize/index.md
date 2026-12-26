---
title: humanize
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Format items in human readable way.

  Formats a byte count in human readable way (e.g. Mb, Gb etc).

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/humanize.go#L72" source_label="vql/functions/humanize.go:72" >}}

Arg | Description | Type
----|-------------|-----
bytes|Format bytes with units (e.g. MB)|int64
ibytes|Format bytes with units (e.g. MiB)|int64
time|Format time (e.g. 2 hours ago)|time.Time
comma|Format integer with comma (e.g. 1,230)|int64
### Description

Format items in human readable way.

Formats a byte count in human readable way (e.g. Mb, Gb etc).


