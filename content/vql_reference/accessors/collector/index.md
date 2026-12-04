---
title: collector
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Open a collector zip file as if it was a directory - automatically
  expand sparse files.

  Open an offline collector zip file as if it was a directory. This
  is similar to the `zip` accessor (see below) but it automatically
  decrypts collections protected using the x509 scheme. Use this
  accessor to transparently read inside encrypted collections.

  This accessor also automatically expands sparse files by zero
  padding them (when possible - if zero padding is unreasonable
  large for this file, we do not expand it).

build:
  list: never
---



{{< vql-meta type="Accessor" platforms="apple|macOS (Intel);linux|Linux (x86_64);windows|Windows (32-bit, x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/collector/collector.go#L468" source_label="accessors/collector/collector.go:468" >}}

### Description

Open a collector zip file as if it was a directory - automatically
expand sparse files.

Open an offline collector zip file as if it was a directory. This
is similar to the `zip` accessor (see below) but it automatically
decrypts collections protected using the x509 scheme. Use this
accessor to transparently read inside encrypted collections.

This accessor also automatically expands sparse files by zero
padding them (when possible - if zero padding is unreasonable
large for this file, we do not expand it).


