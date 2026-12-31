---
title: timestamp
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Convert from different types to a time.Time.

  This is one of the most important functions in VQL. We need to
  convert timestamps very frequently from various
  representations. Most commonly from strings, Unix epoch times etc.

  This function is pretty smart and tries to do the right thing most
  of the time automatically. For example, you can provide the epoch
  parameter as an integer representing seconds since the epoch,
  milliseconds or microseconds since the epoch.

  ```vql
  SELECT timestamp(epoch=1630414425) AS Time1,
         timestamp(epoch=1630414425000) AS Time2,
         timestamp(epoch=1630414425000000) AS Time3,
  FROM scope()
  ```

  You can also provide a string, and `timestamp()` will try to parse
  it by guessing what it represents. For example:

  ```vql
  SELECT timestamp(string='March 3 2019'),
         timestamp(string='07/25/2019 5pm')
  FROM scope()
  ```

  For more control over the parsing of strings, use the `format`
  parameter to specify a template which will be used to parse the
  timestamp.

  The format template uses a constant time as an example of how the
  time is layed out. It represents a template for a timestamp that
  **must** use the following date constants

  * Year: "2006" "06"
  * Month: "Jan" "January"
  * Textual day of the week: "Mon" "Monday"
  * Numeric day of the month: "2" "_2" "02"
  * Numeric day of the year: "__2" "002"
  * Hour: "15" "3" "03" (PM or AM)
  * Minute: "4" "04"
  * Second: "5" "05"
  * AM/PM mark: "PM"
  * "-0700"  ±hhmm
  * "-07:00" ±hh:mm
  * "-07"    ±hh

  ```vql
  SELECT timestamp(string="8/30/2021 6:01:28 PM",
                   format="1/2/2006 3:04:05 PM")
  FROM scope()
  ```

  If the timestamp is ambiguous - i.e. does not specify a timezone
  you can provide a timezone hint using the `PARSE_TZ` VQL
  variable. This will only be used if the timestamp is ambiguous. If
  `PARSE_TZ` is `local` then we use the local timezone on the
  endpoint.

  ### Example

  ```vql
  LET PARSE_TZ <= "local"

  SELECT timestamp(string="Thu Aug 29 2024 21:03"),
         timestamp(string="Thu Aug 29 2024 21:03 CEST")
  FROM scope()
  ```

  The first timestamp will be parsed according to the local timezone
  because it is ambiguous. However, the second timestamp is not
  ambiguous and `PARSE_TZ` has no effect.

  Internally VQL uses Golang's
  [time.Time](https://golang.org/pkg/time/#Time) object to represent
  times and this is what is returned by the `timestamp()` VQL
  function. This object has a number of useful methods which are
  available via fields on the timestamp object:

  ```json
  {
    "Day": 26,
    "Hour": 8,
    "ISOWeek": 2024,
    "IsDST": "false",
    "IsZero": "false",
    "Minute": 53,
    "Month": 3,
    "Nanosecond": 231540468,
    "Second": 37,
    "String": "2024-03-26T06:53:37Z",
    "UTC": "2024-03-26T06:53:37.231540468Z",
    "Unix": 1711436017,
    "UnixMicro": 1711436017231540,
    "UnixMilli": 1711436017231,
    "UnixNano": 1711436017231540500,
    "Weekday": 2,
    "Year": 2024,
    "YearDay": 86,
    "Zone": "SAST"
  }
  ```

  For example `timestamp(epoch=now()).Month` is the current month.

  To perform time manipulations you can convert times back to the
  seconds from epoch, then add/subtract times. For example the
  following calculates the time exactly one day (24 hours) before
  the stated time:

  ```vql
  SELECT timestamp(epoch=timestamp(epoch="2024-03-26T06:53:37Z").Unix - 86400)
  FROM scope()
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/time.go#L154" source_label="vql/functions/time.go:154" >}}

Arg | Description | Type
----|-------------|-----
epoch||Any
cocoatime||int64
mactime|HFS+|int64
winfiletime||int64
string|Guess a timestamp from a string|string
format|A format specifier as per the Golang time.Parse|string
### Description

Convert from different types to a time.Time.

This is one of the most important functions in VQL. We need to
convert timestamps very frequently from various
representations. Most commonly from strings, Unix epoch times etc.

This function is pretty smart and tries to do the right thing most
of the time automatically. For example, you can provide the epoch
parameter as an integer representing seconds since the epoch,
milliseconds or microseconds since the epoch.

```vql
SELECT timestamp(epoch=1630414425) AS Time1,
       timestamp(epoch=1630414425000) AS Time2,
       timestamp(epoch=1630414425000000) AS Time3,
FROM scope()
```

You can also provide a string, and `timestamp()` will try to parse
it by guessing what it represents. For example:

```vql
SELECT timestamp(string='March 3 2019'),
       timestamp(string='07/25/2019 5pm')
FROM scope()
```

For more control over the parsing of strings, use the `format`
parameter to specify a template which will be used to parse the
timestamp.

The format template uses a constant time as an example of how the
time is layed out. It represents a template for a timestamp that
**must** use the following date constants

* Year: "2006" "06"
* Month: "Jan" "January"
* Textual day of the week: "Mon" "Monday"
* Numeric day of the month: "2" "_2" "02"
* Numeric day of the year: "__2" "002"
* Hour: "15" "3" "03" (PM or AM)
* Minute: "4" "04"
* Second: "5" "05"
* AM/PM mark: "PM"
* "-0700"  ±hhmm
* "-07:00" ±hh:mm
* "-07"    ±hh

```vql
SELECT timestamp(string="8/30/2021 6:01:28 PM",
                 format="1/2/2006 3:04:05 PM")
FROM scope()
```

If the timestamp is ambiguous - i.e. does not specify a timezone
you can provide a timezone hint using the `PARSE_TZ` VQL
variable. This will only be used if the timestamp is ambiguous. If
`PARSE_TZ` is `local` then we use the local timezone on the
endpoint.

### Example

```vql
LET PARSE_TZ <= "local"

SELECT timestamp(string="Thu Aug 29 2024 21:03"),
       timestamp(string="Thu Aug 29 2024 21:03 CEST")
FROM scope()
```

The first timestamp will be parsed according to the local timezone
because it is ambiguous. However, the second timestamp is not
ambiguous and `PARSE_TZ` has no effect.

Internally VQL uses Golang's
[time.Time](https://golang.org/pkg/time/#Time) object to represent
times and this is what is returned by the `timestamp()` VQL
function. This object has a number of useful methods which are
available via fields on the timestamp object:

```json
{
  "Day": 26,
  "Hour": 8,
  "ISOWeek": 2024,
  "IsDST": "false",
  "IsZero": "false",
  "Minute": 53,
  "Month": 3,
  "Nanosecond": 231540468,
  "Second": 37,
  "String": "2024-03-26T06:53:37Z",
  "UTC": "2024-03-26T06:53:37.231540468Z",
  "Unix": 1711436017,
  "UnixMicro": 1711436017231540,
  "UnixMilli": 1711436017231,
  "UnixNano": 1711436017231540500,
  "Weekday": 2,
  "Year": 2024,
  "YearDay": 86,
  "Zone": "SAST"
}
```

For example `timestamp(epoch=now()).Month` is the current month.

To perform time manipulations you can convert times back to the
seconds from epoch, then add/subtract times. For example the
following calculates the time exactly one day (24 hours) before
the stated time:

```vql
SELECT timestamp(epoch=timestamp(epoch="2024-03-26T06:53:37Z").Unix - 86400)
FROM scope()
```


