---
title: crypto_rc4
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Apply rc4 to the string and key.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/rc4.go#L67" source_label="vql/functions/rc4.go:67" >}}

Arg | Description | Type
----|-------------|-----
string|String to apply Rc4 encryption|string (required)
key|Rc4 key (1-256bytes).|string (required)
### Description

Apply rc4 to the string and key.

