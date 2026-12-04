---
title: upload_webdav
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Upload files to a WebDAV server.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/webdav_upload.go#L192" source_label="vql/tools/webdav_upload.go:192" >}}

**Required permissions:** `FILESYSTEM_READ`, `NETWORK`

Arg | Description | Type
----|-------------|-----
file|The file to upload|OSPath (required)
name|The name that the file should have on the server|string
accessor|The accessor to use|string
url|The WebDAV url|string (required)
basic_auth_user|The username to use in HTTP basic auth|string
basic_auth_password|The password to use in HTTP basic auth|string
noverifycert|Skip TLS Verification (deprecated in favor of SkipVerify)|bool
skip_verify|Skip TLS Verification|bool
user_agent|If specified, set a HTTP User-Agent.|string
### Description

Upload files to a WebDAV server.

