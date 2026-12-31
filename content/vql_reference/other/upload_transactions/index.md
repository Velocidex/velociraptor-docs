---
title: upload_transactions
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  View the outstanding transactions for uploads.
build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/upload_transactions.go#L89" source_label="vql/server/flows/upload_transactions.go:89" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
client_id||string (required)
flow_id||string
### Description

View the outstanding transactions for uploads.

