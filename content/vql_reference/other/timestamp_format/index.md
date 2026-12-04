---
title: timestamp_format
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Format a timestamp into a string.

  This uses the same type of format string as described
  https://pkg.go.dev/time#Time.Format . You can also use any of the
  constants described in https://pkg.go.dev/time#pkg-constants as a
  shorthand to common time formatting directives.

  The output timezone is UTC by default but can be changed using the
  `TZ` VQL variable.

  ### Example

  ```vql
  LET TZ="Europe/Berlin"

  SELECT timestamp_format(time=now(), format="RFC3339") FROM scope()

  > "2024-08-29T02:05:23+02:00"
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/time.go#L451" source_label="vql/functions/time.go:451" >}}

Arg | Description | Type
----|-------------|-----
time|Time to format|Any (required)
format|A format specifier as per the Golang time.Format. Additionally any constants specified in https://pkg.go.dev/time#pkg-constants can be used.|string
### Description

Format a timestamp into a string.

This uses the same type of format string as described
https://pkg.go.dev/time#Time.Format . You can also use any of the
constants described in https://pkg.go.dev/time#pkg-constants as a
shorthand to common time formatting directives.

The output timezone is UTC by default but can be changed using the
`TZ` VQL variable.

### Example

```vql
LET TZ="Europe/Berlin"

SELECT timestamp_format(time=now(), format="RFC3339") FROM scope()

> "2024-08-29T02:05:23+02:00"
```


