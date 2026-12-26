---
title: cache_dns
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Add a DNS record to the cache..
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/dns/tracker.go#L128" source_label="vql/tools/dns/tracker.go:128" >}}

Arg | Description | Type
----|-------------|-----
name|The domain name to cache |string (required)
ip|The ip of the domain|string (required)
### Description

Add a DNS record to the cache..

