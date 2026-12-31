---
title: mock_filesystem
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Mock the filesystem - used for tests.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/mock/mock.go#L157" source_label="accessors/mock/mock.go:157" >}}

Arg | Description | Type
----|-------------|-----
fs|The filesystem to mock.|ordereddict.Dict (required)
accessor|One or more accessors to bind the mock filesystem on.|list of string (required)
### Description

Mock the filesystem - used for tests.

