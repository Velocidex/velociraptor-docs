---
title: gcs_pubsub_publish
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Publish a message to Google PubSub.
build:
  list: never
---



{{< vql-meta type="Function" platforms="linux|Linux (Sumo)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/gcs_pubsub_publish.go#L98" source_label="vql/tools/gcs_pubsub_publish.go:98" >}}

**Required permissions:** `NETWORK`

Arg | Description | Type
----|-------------|-----
topic|The topic to publish to|string (required)
project_id|The project id to publish to|string (required)
msg|Message to publish to Pubsub|Any (required)
credentials|The credentials to use|string (required)
attributes|The publish attributes|ordereddict.Dict (required)
### Description

Publish a message to Google PubSub.

