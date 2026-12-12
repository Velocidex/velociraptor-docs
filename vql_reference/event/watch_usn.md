# watch_usn



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/usn/usn.go#L309" source_label="vql/parsers/usn/usn.go:309" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
device|The device file to open (as an NTFS device).|string (required)
### Description

Watch the USN journal from a device.


