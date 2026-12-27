---
title: verify
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  verify an artifact or a VQL query

  This function will verify the artifact or query and flag any potential errors or warnings.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/golang/verify.go#L150" source_label="vql/golang/verify.go:150" >}}

Arg | Description | Type
----|-------------|-----
artifact|The artifact to verify. This can be an artifact source in yaml or json or the name of an artifact|string
query|Verify this VQL instead of an artifact|string
repository|The repository to use for verification, if not set, we default to the global repository.|string
disable_override|If set, we do not allow override of built-in artifacts (allowed by default)|bool
### Description

verify an artifact or a VQL query

This function will verify the artifact or query and flag any potential errors or warnings.


