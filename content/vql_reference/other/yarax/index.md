---
title: yarax
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Scan files using yara rules (Using the new yarax engine).

  This is an experimental new functionality to use the
  [YaraX](https://github.com/VirusTotal/yara-x) project instead of
  the more traditional C based Yara engine.

  One of the biggest issues for Velociraptor integration is the very
  large size of the `YaraX` library (which is written in
  Rust). Including `YaraX` in Velociraptor will increase our binary
  size by a third (about 25Mb) for a single experimental plugin.

  Therefore, we have decided to distribute `YaraX` as a [third party
  tool](https://docs.velociraptor.app/docs/artifacts/tools/) and
  load the DLL at runtime.

  You must specify a lambda function to the `dll_path` parameter
  which will be evaluated only if needed. The function should return
  the absolute path to the YaraX DLL on disk. Once the dll is
  loaded, it is not unloaded again. This way you can avoid having to
  download or hash the dll until actually needed.

  ### Limiting the number of hits.

  At most `number` hits are reported for each file (by default
  1). Hits are counted across all the rules, and rules are reported
  in the order they are declared. Therefore by default only the first
  matching rule is reported for each file.

  To see hits from all the matching rules, increase `number` and
  declare the most important rules first.

  When a large file has to be read in blocks, hits from the first
  block are reported before hits from the rest of the file.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="linux|Linux (x86_64, Sumo);windows|Windows (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/common/yarax.go#L708" source_label="vql/common/yarax.go:708" >}}

**Required permissions:** `FILESYSTEM_READ`, `EXECVE`

Arg | Description | Type
----|-------------|-----
rules|Yara rules in the yara DSL or after being compiled by the yarac compiler.|string
files|The list of files to scan.|list of Any (required)
accessor|Accessor (e.g. ntfs,file)|string
context|How many bytes to include around each hit|int
start|The start offset to scan|uint64
end|End scanning at this offset (100mb)|uint64
number|Stop scanning each file after this many hits across all rules (1).|int64
blocksize|Blocksize for scanning (10mb).|uint64
key|If set use this key to cache the  yara rules.|string
namespace|The Yara namespace to use.|string
vars|The Yara variables to use.|ordereddict.Dict
dll_path|Function to resolve path to the yarax DLL|Lambda (required)
force_buffers|Force buffer scan in all cases.|bool
### Description

Scan files using yara rules (Using the new yarax engine).

This is an experimental new functionality to use the
[YaraX](https://github.com/VirusTotal/yara-x) project instead of
the more traditional C based Yara engine.

One of the biggest issues for Velociraptor integration is the very
large size of the `YaraX` library (which is written in
Rust). Including `YaraX` in Velociraptor will increase our binary
size by a third (about 25Mb) for a single experimental plugin.

Therefore, we have decided to distribute `YaraX` as a [third party
tool](https://docs.velociraptor.app/docs/artifacts/tools/) and
load the DLL at runtime.

You must specify a lambda function to the `dll_path` parameter
which will be evaluated only if needed. The function should return
the absolute path to the YaraX DLL on disk. Once the dll is
loaded, it is not unloaded again. This way you can avoid having to
download or hash the dll until actually needed.

### Limiting the number of hits.

At most `number` hits are reported for each file (by default
1). Hits are counted across all the rules, and rules are reported
in the order they are declared. Therefore by default only the first
matching rule is reported for each file.

To see hits from all the matching rules, increase `number` and
declare the most important rules first.

When a large file has to be read in blocks, hits from the first
block are reported before hits from the rest of the file.


