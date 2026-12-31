---
title: wmi_events
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Executes an evented WMI queries asynchronously.

  This plugin sets up a [WMI event](https://docs.microsoft.com/en-us/windows/desktop/wmisdk/receiving-a-wmi-event) listener query.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="windows|Windows (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/windows/wmi/events.go#L196" source_label="vql/windows/wmi/events.go:196" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
query|WMI query to run.|string (required)
namespace|WMI namespace|string (required)
wait|Wait this many seconds for events and then quit.|int64 (required)
### Description

Executes an evented WMI queries asynchronously.

This plugin sets up a [WMI event](https://docs.microsoft.com/en-us/windows/desktop/wmisdk/receiving-a-wmi-event) listener query.


