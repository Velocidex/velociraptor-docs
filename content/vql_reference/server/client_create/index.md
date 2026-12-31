---
title: client_create
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Create a new client in the data store.
build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/clients/new.go#L151" source_label="vql/server/clients/new.go:151" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
first_seen_at||time.Time
last_seen_at||time.Time
labels||list of string
os|What type of OS this is (default offline)|string
hostname|The hostname of the system|string
client_id|if set we use this client id otherwise we make a new one|string
mac_addresses||list of string
### Description

Create a new client in the data store.

