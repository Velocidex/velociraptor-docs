---
title: hunt
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Create and launch a hunt.

  This function will create a new hunt to collect the specified
  artifacts. The artifacts to collect are provided in the
  `artifacts` parameter. Artifact parameters are provided in the
  `spec` parameter (see example below).

  ### Notes

  1. In the GUI hunts are always created in the paused
  state. This is not the default state when using this function (all
  hunts are immediately active - if you want the hunt to be created
  in the paused state provide the `pause=TRUE` parameter).

  2. The expiry time is specified in any of the usual time
  specification ways (seconds since epoch, or ISO format like
  "2021-10-02"). If the expiry time is in the past, the hunt will
  not be created.

  ```vql
  SELECT hunt(
      description="A general hunt",
      artifacts='Windows.KapeFiles.Targets',
      spec=dict(`Windows.KapeFiles.Targets`=dict(
          Device ='C:', VSSAnalysis='Y', KapeTriage='Y')),
      expires=now() + 18000)
  FROM scope()
  ```

  3. Hunt conditions are combined. A client must match every
     condition that is set: the `os`, one of the `include_labels`,
     the `hostname_regex` and each key in `metadata`. It must also
     have none of the `exclude_labels`. The regular expressions are
     case insensitive and are not anchored. A client that does not
     have a metadata key is matched as if the value was empty.

  4. Only the metadata keys listed in `Defaults.indexed_client_metadata`
     in the server config can be used in `metadata`. These are kept in
     memory with the client record, so checking them does not read the
     datastore.

  ```vql
  SELECT hunt(
      description="Finance domain controllers",
      artifacts='Generic.Client.Info',
      os='windows',
      include_labels='Servers',
      hostname_regex='^dc[0-9]+',
      metadata=dict(department='^finance$'))
  FROM scope()
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/hunts/create.go#L279" source_label="vql/server/hunts/create.go:279" >}}

**Required permissions:** `START_HUNT`, `ORG_ADMIN`

Arg | Description | Type
----|-------------|-----
description|Description of the hunt|string
tags|A list of tags to add to the hunt|list of string
artifacts|A list of artifacts to collect|list of string (required)
expires|A time for expiry (e.g. now() + 1800)|LazyExpr
spec|Parameters to apply to the artifacts|Any
timeout|Set query timeout (default 10 min)|uint64
ops_per_sec|Set query ops_per_sec value|float64
cpu_limit|Set query ops_per_sec value|float64
iops_limit|Set query ops_per_sec value|float64
max_rows|Max number of rows to fetch|uint64
max_bytes|Max number of bytes to upload|uint64
pause|If specified the new hunt will be in the paused state|bool
client_limit|Schedule the hunt on at most this many clients|uint64
include_labels|If specified only include these labels|list of string
exclude_labels|If specified exclude these labels|list of string
os|If specified target this OS|string
hostname_regex|If specified only include clients with a hostname or FQDN that matches this regex|string
metadata|If specified only include clients with matching metadata. A dict of metadata key to a regex for the value. The keys must be listed in Defaults.indexed_client_metadata.|ordereddict.Dict
org_id|If set the collection will be started in the specified orgs.|list of string
### Description

Create and launch a hunt.

This function will create a new hunt to collect the specified
artifacts. The artifacts to collect are provided in the
`artifacts` parameter. Artifact parameters are provided in the
`spec` parameter (see example below).

### Notes

1. In the GUI hunts are always created in the paused
state. This is not the default state when using this function (all
hunts are immediately active - if you want the hunt to be created
in the paused state provide the `pause=TRUE` parameter).

2. The expiry time is specified in any of the usual time
specification ways (seconds since epoch, or ISO format like
"2021-10-02"). If the expiry time is in the past, the hunt will
not be created.

```vql
SELECT hunt(
    description="A general hunt",
    artifacts='Windows.KapeFiles.Targets',
    spec=dict(`Windows.KapeFiles.Targets`=dict(
        Device ='C:', VSSAnalysis='Y', KapeTriage='Y')),
    expires=now() + 18000)
FROM scope()
```

3. Hunt conditions are combined. A client must match every
   condition that is set: the `os`, one of the `include_labels`,
   the `hostname_regex` and each key in `metadata`. It must also
   have none of the `exclude_labels`. The regular expressions are
   case insensitive and are not anchored. A client that does not
   have a metadata key is matched as if the value was empty.

4. Only the metadata keys listed in `Defaults.indexed_client_metadata`
   in the server config can be used in `metadata`. These are kept in
   memory with the client record, so checking them does not read the
   datastore.

```vql
SELECT hunt(
    description="Finance domain controllers",
    artifacts='Generic.Client.Info',
    os='windows',
    include_labels='Servers',
    hostname_regex='^dc[0-9]+',
    metadata=dict(department='^finance$'))
FROM scope()
```


