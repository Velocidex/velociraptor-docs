# tlsh_hash



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/functions/tlsh.go#L66" source_label="vql/functions/tlsh.go:66" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
path|Path to open and hash.|OSPath (required)
accessor|The accessor to use|string
### Description

Calculate the tlsh hash of a file.


