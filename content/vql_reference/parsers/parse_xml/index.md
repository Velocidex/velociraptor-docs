---
title: parse_xml
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse an XML document into a dict like object.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/xml.go#L79" source_label="vql/parsers/xml.go:79" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
file|XML file to open.|OSPath (required)
accessor|The accessor to use|string
### Description

Parse an XML document into a dict like object.


