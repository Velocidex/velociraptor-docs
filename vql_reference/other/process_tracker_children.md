# process_tracker_children



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/process/children.go#L46" source_label="vql/tools/process/children.go:46" >}}

Arg | Description | Type
----|-------------|-----
id|Process ID.|string (required)
max_items|The maximum number of process entries to return (default 10)|int64
### Description

Get all children of a process.


