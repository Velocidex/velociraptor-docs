---
title: certificates
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Collect certificate from the system trust store.

  This plugin uses the Windows APIs to fetch the certificates. You
  might also want to look at the `Windows.System.RootCAStore`
  artifact.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/crypto.go#L193" source_label="vql/windows/crypto.go:193" >}}

**Required permissions:** `MACHINE_STATE`

### Description

Collect certificate from the system trust store.

This plugin uses the Windows APIs to fetch the certificates. You
might also want to look at the `Windows.System.RootCAStore`
artifact.


