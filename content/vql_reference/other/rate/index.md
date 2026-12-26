---
title: rate
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Calculates the rate (derivative) between two quantities.

  For example if a monitoring plugin returns an absolute value
  sampled in time (e.g. bytes transferred sampled every second) then
  the rate() plugin can calculate the average bytes/sec.

  This function works by remembering the values of x and y from the
  previous row and applying the current rows values.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/aggregates/stats.go#L33" source_label="vql/aggregates/stats.go:33" >}}

Arg | Description | Type
----|-------------|-----
x|The X float|float64 (required)
y|The Y float|float64 (required)
### Description

Calculates the rate (derivative) between two quantities.

For example if a monitoring plugin returns an absolute value
sampled in time (e.g. bytes transferred sampled every second) then
the rate() plugin can calculate the average bytes/sec.

This function works by remembering the values of x and y from the
previous row and applying the current rows values.


