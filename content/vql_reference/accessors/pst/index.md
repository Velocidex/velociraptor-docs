---
title: pst
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  An accessor to open attachments in PST files.

  This accessor allows opening of attachments for scanning or reading.

  The OSPath used is structured in the form:

  {
    Path: "Msg/<msg_id>/Att/<attach_id>/filename",
    DelegatePath: <path to PST file>,
    DelegateAccessor: <accessor for PST file>
  }



build:
  list: never
---



{{< vql-meta type="Accessor" platforms="linux|Linux (x86_64);windows|Windows (x86_64)" source_url="https://github.com/Velocidex/velociraptor/blob/master/accessors/pst/pst_accessor.go#L56" source_label="accessors/pst/pst_accessor.go:56" >}}

**Required permissions:** `FILESYSTEM_READ`

### Description

An accessor to open attachments in PST files.

This accessor allows opening of attachments for scanning or reading.

The OSPath used is structured in the form:

{
  Path: "Msg/<msg_id>/Att/<attach_id>/filename",
  DelegatePath: <path to PST file>,
  DelegateAccessor: <accessor for PST file>
}




