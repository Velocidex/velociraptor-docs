---
title: carve_usn
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Carve for the USN journal entries from a device.

  In practice the USN journal is set to roll over fairly quickly
  (default size is usually 32Mb). On busy systems this will lead to
  loss of valuable information.

  This plugin carves the raw device for USN entries. Usual caveats
  apply for all carved data, however this will often recover entries
  from a long time before the roll over.

  This plugin can take a long time!

  ### Example

  ```vql
  SELECT * FROM carve_usn(device='''\\.\C:''')
  ```

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/usn/carver.go#L232" source_label="vql/parsers/usn/carver.go:232" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
device|The device file to open.|OSPath
image_filename|A raw image to open. You can also provide the accessor if using a raw image file.|OSPath
accessor|The accessor to use.|string
mft_filename|A path to a raw $MFT file to use for path resolution.|OSPath
usn_filename|A path to a raw USN file to carve. If not provided we carve the image file or the device.|OSPath
start|Starting offset.|uint64
length|How long to scan for.|uint64
### Description

Carve for the USN journal entries from a device.

In practice the USN journal is set to roll over fairly quickly
(default size is usually 32Mb). On busy systems this will lead to
loss of valuable information.

This plugin carves the raw device for USN entries. Usual caveats
apply for all carved data, however this will often recover entries
from a long time before the roll over.

This plugin can take a long time!

### Example

```vql
SELECT * FROM carve_usn(device='''\\.\C:''')
```


