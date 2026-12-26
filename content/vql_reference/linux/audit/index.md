---
title: audit
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Register as an audit daemon in the kernel.

  On Linux the audit subsystem provides real time information about
  kernel auditable events. This plugin registers as a consumer and
  returns parsed events as rows.

  You should configure the audit subsystem using the `auditctl`
  binary before using this plugin.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="linux|Linux (x86_64, arm64, Sumo)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/linux/audit.go#L56" source_label="vql/linux/audit.go:56" >}}

**Required permissions:** `MACHINE_STATE`

### Description

Register as an audit daemon in the kernel.

On Linux the audit subsystem provides real time information about
kernel auditable events. This plugin registers as a consumer and
returns parsed events as rows.

You should configure the audit subsystem using the `auditctl`
binary before using this plugin.


