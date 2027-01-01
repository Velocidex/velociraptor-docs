# read_crypto_file



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/crypto/reader.go#L115" source_label="vql/server/crypto/reader.go:115" >}}

**Required permissions:** `FILESYSTEM_READ`

Arg | Description | Type
----|-------------|-----
filename|Path to the file to write|OSPath (required)
accessor|The accessor to use|string
### Description

Read a previously stored encrypted local storage file.


