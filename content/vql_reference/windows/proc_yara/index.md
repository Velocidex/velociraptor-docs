---
title: proc_yara
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Scan processes using yara rules.

  This plugin uses yara's own engine to scan process memory for the
  signatures.

  {{% notice note %}}

  Process memory access depends on having the
  [SeDebugPrivilege](https://mskb.pkisolutions.com/kb/131065) which
  depends on how Velociraptor was started. Even when running as
  System, some processes are not accessible.

  {{% /notice %}}

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/common/yara.go#L606" source_label="vql/common/yara.go:606" >}}

**Required permissions:** `MACHINE_STATE`

Arg | Description | Type
----|-------------|-----
rules|Yara rules|string (required)
pid|The pid to scan|int (required)
context|Return this many bytes either side of a hit|int
key|If set use this key to cache the  yara rules.|string
namespace|The Yara namespace to use.|string
vars|The Yara variables to use.|ordereddict.Dict
number|Stop after this many hits across all rules (1).|int64
### Description

Scan processes using yara rules.

This plugin uses yara's own engine to scan process memory for the
signatures.

{{% notice note %}}

Process memory access depends on having the
[SeDebugPrivilege](https://mskb.pkisolutions.com/kb/131065) which
depends on how Velociraptor was started. Even when running as
System, some processes are not accessible.

{{% /notice %}}


