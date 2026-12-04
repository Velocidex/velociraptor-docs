---
title: sigma_log_sources
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Constructs a Log sources object to be used in sigma rules. Call with args being category/product/service and values being stored queries. You may use a * as a placeholder for any of these fields.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/sigma/logsource.go#L123" source_label="vql/sigma/logsource.go:123" >}}

### Description

Constructs a Log sources object to be used in sigma rules. Call with args being category/product/service and values being stored queries. You may use a * as a placeholder for any of these fields.

