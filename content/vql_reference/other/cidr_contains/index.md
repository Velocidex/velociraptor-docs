---
title: cidr_contains
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Calculates if an IP address falls within a range of CIDR specified
  networks.

  ### Example

  ```vql
  SELECT cidr_contains(ip="192.168.0.132",
                       ranges=["192.168.0.0/24", "127.0.0.1/8"])
  FROM scope()
  ```
  ### See also

  - [ip]({{< ref "/vql_reference/other/ip/" >}}): Format an IP address.
  - [geoip]({{< ref "/vql_reference/other/geoip/" >}}): Lookup an IP Address
    using the MaxMind GeoIP database.

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/networking/cidrmatch.go#L57" source_label="vql/networking/cidrmatch.go:57" >}}

Arg | Description | Type
----|-------------|-----
ip|An IP address|string (required)
ranges|A list of CIDR notation network ranges|list of string (required)
### Description

Calculates if an IP address falls within a range of CIDR specified
networks.

### Example

```vql
SELECT cidr_contains(ip="192.168.0.132",
                     ranges=["192.168.0.0/24", "127.0.0.1/8"])
FROM scope()
```
### See also

- [ip]({{< ref "/vql_reference/other/ip/" >}}): Format an IP address.
- [geoip]({{< ref "/vql_reference/other/geoip/" >}}): Lookup an IP Address
  using the MaxMind GeoIP database.


