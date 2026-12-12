# stat



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/filesystem/filesystem.go#L399" source_label="vql/filesystem/filesystem.go:399" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|One or more files to open.|OSPath (required)
accessor|An accessor to use.|string
### Description

Get file information. Unlike glob() this does not support wildcards.


