---
title: parse_pkcs7
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse a DER encoded pkcs7 string into an object.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/crypto/pkcs7.go#L27" source_label="vql/parsers/crypto/pkcs7.go:27" >}}

Arg | Description | Type
----|-------------|-----
data|PKCS7 DER encoded string.|string (required)
### Description

Parse a DER encoded pkcs7 string into an object.

