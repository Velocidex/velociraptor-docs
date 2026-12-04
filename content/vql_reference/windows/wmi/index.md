---
title: wmi
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Execute simple WMI queries synchronously.

  This plugin issues a WMI query and returns its rows directly. The
  exact format of the returned row depends on the WMI query issued.

  This plugin creates a bridge between WMI and VQL and it is a very
  commonly used plugin for inspecting the state of windows systems.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/wmi/wmi.go#L141" source_label="vql/windows/wmi/wmi.go:141" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
query|The WMI query to issue.|string (required)
namespace|The WMI namespace to use (ROOT/CIMV2)|string
### Description

Execute simple WMI queries synchronously.

This plugin issues a WMI query and returns its rows directly. The
exact format of the returned row depends on the WMI query issued.

This plugin creates a bridge between WMI and VQL and it is a very
commonly used plugin for inspecting the state of windows systems.


