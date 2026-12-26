---
title: shell_session_control
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Control a previously created shell session.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/shell/session.go#L68" source_label="vql/tools/shell/session.go:68" >}}

**Required permissions:** `EXECVE`

Arg | Description | Type
----|-------------|-----
name|The name of the shell session.|string
stdin|Write this string to the session stdin.|string
close_stdin|If specified we close the stdin of the session. This will usually terminate the session gracefully.|bool
kill|If specified we kill the session.|bool
### Description

Control a previously created shell session.

