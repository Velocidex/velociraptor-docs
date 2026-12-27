---
title: Server.Hunts.List
description: "Enumerates scheduled hunts showing hunt IDs, artifacts, and status.\n"
type: docs-no-toc
hidden: true
sitemap:
  disable: true
tags: [Server Artifact]
build:
  list: never
---

Enumerates scheduled hunts showing hunt IDs, artifacts, and status.


---

````yaml
name: Server.Hunts.List
description: |
  Enumerates scheduled hunts showing hunt IDs, artifacts, and status.

type: SERVER

required_permissions:
  - READ_RESULTS

sources:
  - query: |
      SELECT hunt_id,
             timestamp(epoch=create_time) as Created,
             join(array=start_request.artifacts, sep=",") as Artifact,
             state
      FROM hunts()
````


