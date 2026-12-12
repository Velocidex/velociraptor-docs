# parse_recyclebin



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/recyclebin.go#L44" source_label="vql/parsers/recyclebin.go:44" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|Files to be parsed.|list of OSPath (required)
accessor|The accessor to use.|string
### Description

Parses a $I file found in the $Recycle.Bin


