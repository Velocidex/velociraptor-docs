---
title: collect
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Collect artifacts into a local file.

  This plugin is essentially the same as the `velociraptor artifacts
  collect --output file.zip` command. It will collect the artifacts
  into a zip file.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/collector/collector.go#L191" source_label="vql/tools/collector/collector.go:191" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
artifacts|A list of artifacts to collect.|list of string
output|A path to write the output file on.|string
report|A path to write the report on (deprecated and ignored).|string
args|Optional parameters.|Any
password|An optional password to encrypt the collection zip.|string
format|Output format (csv, jsonl, csv_only).|string
artifact_definitions|Optional additional custom artifacts.|Any
template|(Deprecated Ignored).|string
level|Compression level between 0 (no compression) and 9.|int64
ops_per_sec|Rate limiting for collections (deprecated).|int64
cpu_limit|Set query cpu_limit value|float64
iops_limit|Set query iops_limit value|float64
progress_timeout|If no progress is detected in this many seconds, we terminate the query and output debugging information|float64
timeout|Total amount of time in seconds, this collection will take. Collection is cancelled when timeout is exceeded.|float64
metadata|Metadata to store in the zip archive. Outputs to metadata.json in top level of zip file.|StoredQuery
concurrency|Number of concurrent collections.|int64
remapping|A Valid remapping configuration in YAML or JSON format.|string
### Description

Collect artifacts into a local file.

This plugin is essentially the same as the `velociraptor artifacts
collect --output file.zip` command. It will collect the artifacts
into a zip file.


