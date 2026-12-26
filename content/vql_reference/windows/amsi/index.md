---
title: amsi
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  AMSI is an interface on windows to scan a string for malware. This
  function submits the string to the AMSI system and receives a
  determination if it is malware.

build:
  list: never
---



{{< vql-meta type="Function" platforms="windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/amsi.go#L88" source_label="vql/windows/amsi.go:88" >}}

Arg | Description | Type
----|-------------|-----
string|A string to scan|string (required)
### Description

AMSI is an interface on windows to scan a string for malware. This
function submits the string to the AMSI system and receives a
determination if it is malware.


