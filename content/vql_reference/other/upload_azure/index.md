---
title: upload_azure
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Upload files to Azure Blob Storage Service.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/azure_upload.go#L156" source_label="vql/tools/azure_upload.go:156" >}}

**Required permissions:** `FILESYSTEM_READ`, `NETWORK`

Arg | Description | Type
----|-------------|-----
file|The file to upload|OSPath (required)
name|The name of the file that should be stored on the server|string
accessor|The accessor to use|string
sas_url|A SAS URL to use for upload to the container.|string (required)
### Description

Upload files to Azure Blob Storage Service.

