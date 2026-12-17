---
title: Generic.Client.VQL
description: "Runs an arbitrary VQL query on the endpoint.\n"
type: docs-no-toc
hidden: true
sitemap:
  disable: true
tags: [Client Artifact]
build:
  list: never
---

Runs an arbitrary VQL query on the endpoint.


---

````yaml
name: Generic.Client.VQL
description: |
  Runs an arbitrary VQL query on the endpoint.

# This artifact can literally run anything!
required_permissions:
  - EXECVE

implied_permissions:
  - IMPERSONATION
  - FILESYSTEM_WRITE

parameters:
  - name: Command
    default: SELECT * FROM info()

sources:
  - query: |
      SELECT _SessionId, *
      FROM query(query=Command, env=dict(config=config))

  - name: Overview
    query: |
      SELECT _SessionId, timestamp(epoch=now()) AS Timestamp, Command
      FROM scope()
````


