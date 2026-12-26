---
title: shell_session
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Recreate or retrieve a shell session handle.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/shell/shell_service.go#L383" source_label="vql/tools/shell/shell_service.go:383" >}}

**Required permissions:** `EXECVE`

Arg | Description | Type
----|-------------|-----
argv|Argv to run the command with.|list of string (required)
env|Environment variables to launch with.|ordereddict.Dict
cwd|If specified we change to this working directory first.|string
secret|The name of a secret to use.|string
name|The name of the shell session. If the session already exists, we just return a handle to it.|string
### Description

Recreate or retrieve a shell session handle.

