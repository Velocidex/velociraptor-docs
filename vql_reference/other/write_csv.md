# write_csv



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/csv/csv.go#L322" source_label="vql/parsers/csv/csv.go:322" >}}

**Required permissions:** `FILESYSTEM_WRITE`

Arg | Description | Type
----|-------------|-----
filename|CSV files to open|OSPath (required)
accessor|The accessor to use|string
query|query to write into the file.|StoredQuery (required)
### Description

Write a query into a CSV file.


