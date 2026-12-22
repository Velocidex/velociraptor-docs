# uploads



{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/flows/uploads.go#L259" source_label="vql/server/flows/uploads.go:259" >}}

**Required permissions:** `READ_RESULTS`

Arg | Description | Type
----|-------------|-----
client_id|The client id to extract|string
flow_id|A flow ID (client or server artifacts)|string
hunt_id|A hunt ID|string
notebook_id|A notebook ID|string
### Description

Retrieve information about a flow's uploads.


