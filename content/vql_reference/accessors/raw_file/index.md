---
title: raw_file
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Access the filesystem using the OS API.

  This accessor allows to read raw devices. On Windows, raw files
  need to be read in aligned page size. This accessor ensures reads
  are buffered into page size buffers to make it safe for VQL to
  read the device in arbitrary alignment.

  We do not support directory operations on raw devices, so this
  accessor can not be used in the `glob()` plugin.

  Additionally this accessor does not attempt to interpret the
  device part of the path components. It will pass the full path
  string to the underlying OS APIs. This allows us to read arbitrary
  devices.

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/raw_file/raw_file.go#L58" source_label="accessors/raw_file/raw_file.go:58" >}}

**Required permissions:** `FILESYSTEM_READ`

### Description

Access the filesystem using the OS API.

This accessor allows to read raw devices. On Windows, raw files
need to be read in aligned page size. This accessor ensures reads
are buffered into page size buffers to make it safe for VQL to
read the device in arbitrary alignment.

We do not support directory operations on raw devices, so this
accessor can not be used in the `glob()` plugin.

Additionally this accessor does not attempt to interpret the
device part of the path components. It will pass the full path
string to the underlying OS APIs. This allows us to read arbitrary
devices.


