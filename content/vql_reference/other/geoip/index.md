---
title: geoip
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Lookup an IP Address using the MaxMind GeoIP database.

  You can get a copy of the database from https://www.maxmind.com/.

  The database must be locally accessible so geoip lookup is typically done
  only on the server.

  ### See also

  - [cidr_contains]({{< ref "/vql_reference/other/cidr_contains/" >}}):
    Calculates if an IP address falls within a range of CIDR specified
    networks.
  - [ip]({{< ref "/vql_reference/other/ip/" >}}): Format an IP address.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/geoip.go#L107" source_label="vql/tools/geoip.go:107" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
ip|IP Address to lookup.|string (required)
db|Path to the MaxMind GeoIP Database.|string (required)
### Description

Lookup an IP Address using the MaxMind GeoIP database.

You can get a copy of the database from https://www.maxmind.com/.

The database must be locally accessible so geoip lookup is typically done
only on the server.

### See also

- [cidr_contains]({{< ref "/vql_reference/other/cidr_contains/" >}}):
  Calculates if an IP address falls within a range of CIDR specified
  networks.
- [ip]({{< ref "/vql_reference/other/ip/" >}}): Format an IP address.


