---
title: compress
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Compress a file using GZip.

  The file is compressed using gzip. You can change the location of
  the output using the output parameter.

  Note that output is a required parameter - you can consult how
  paths are handled in Velociraptor to correctly manipulate paths

  https://docs.velociraptor.app/docs/forensic/filesystem/paths/

  ## Example

  ```vql
  SELECT OSPath, compress(path=OSPath, output=OSPath.Dirname + ( OSPath.Basename + ".gz")) AS Compressed
  FROM glob(globs="C:/Windows/*.exe")
  ```

  Unlike the common `gzip` utility the file is not removed after compression.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/compress.go#L99" source_label="vql/server/compress.go:99" >}}

**Required permissions:** `FILESYSTEM_WRITE`, `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
path|A path to compress|OSPath (required)
accessor|Accessor (e.g. ntfs,file)|string
output|A path to write the output - default is the path with a .gz extension|string (required)
### Description

Compress a file using GZip.

The file is compressed using gzip. You can change the location of
the output using the output parameter.

Note that output is a required parameter - you can consult how
paths are handled in Velociraptor to correctly manipulate paths

https://docs.velociraptor.app/docs/forensic/filesystem/paths/

## Example

```vql
SELECT OSPath, compress(path=OSPath, output=OSPath.Dirname + ( OSPath.Basename + ".gz")) AS Compressed
FROM glob(globs="C:/Windows/*.exe")
```

Unlike the common `gzip` utility the file is not removed after compression.


