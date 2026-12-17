# watch_monitoring



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/monitoring.go#L265" source_label="vql/server/flows/monitoring.go:265" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
artifact|The artifact to watch|string (required)
### Description

Watch clients' monitoring log. This is an event plugin. This
plugin will produce events from all clients.



