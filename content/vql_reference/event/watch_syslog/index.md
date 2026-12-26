---
title: watch_syslog
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Watch a syslog file and stream events from it.

  When the plugin starts watching, it seeks to the end of the file
  and forwards any new lines from it.

  This plugin will tail a line delimited text file and emit rows for
  each new line that appears in the file (It does not have to be a
  syslog file, as many programs log into a line delimited text
  file).

  You can specify a set of non-existent files in the `filename` arg
  and the plugin will wait for the files to appear, then stream
  their content. When new files appear, the plugin will also dump
  their entire file content to ensure no lines are missed.

  Sometimes it is not known in advance what the filename is, so in
  this case you can specify the query parameter to search for new
  files to watch periodically. If a new file appears, this plugin
  will dump all its existing lines then seek to the end of the file
  and continue dumping any new lines (So no lines should be missed).

  ## Example (Dynamic watcher):

  ```vql
  SELECT OSPath, Line
  FROM watch_syslog(query={
      SELECT OSPath FROM glob(globs='/var/log/logfile*.log')
  })
  ```

  ## Example:

  The following will watch a static file (this can not be a glob).

  ```vql
  SELECT OSPath, Line
  FROM watch_syslog(filename='/var/log/logfile.log')
  ```

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/syslog/scanner.go#L339" source_label="vql/parsers/syslog/scanner.go:339" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|A list of log files to parse.|list of OSPath
accessor|The accessor to use.|string
buffer_size|Maximum size of line buffer.|int
query|If specified we run this query periodically to watch for new files. Rows must have an OSPath column.|StoredQuery
### Description

Watch a syslog file and stream events from it.

When the plugin starts watching, it seeks to the end of the file
and forwards any new lines from it.

This plugin will tail a line delimited text file and emit rows for
each new line that appears in the file (It does not have to be a
syslog file, as many programs log into a line delimited text
file).

You can specify a set of non-existent files in the `filename` arg
and the plugin will wait for the files to appear, then stream
their content. When new files appear, the plugin will also dump
their entire file content to ensure no lines are missed.

Sometimes it is not known in advance what the filename is, so in
this case you can specify the query parameter to search for new
files to watch periodically. If a new file appears, this plugin
will dump all its existing lines then seek to the end of the file
and continue dumping any new lines (So no lines should be missed).

## Example (Dynamic watcher):

```vql
SELECT OSPath, Line
FROM watch_syslog(query={
    SELECT OSPath FROM glob(globs='/var/log/logfile*.log')
})
```

## Example:

The following will watch a static file (this can not be a glob).

```vql
SELECT OSPath, Line
FROM watch_syslog(filename='/var/log/logfile.log')
```


