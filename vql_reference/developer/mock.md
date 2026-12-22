# mock



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/remapping/mocker.go#L320" source_label="vql/remapping/mocker.go:320" >}}

Arg | Description | Type
----|-------------|-----
plugin|The plugin to mock|string
function|The function to mock|string
artifact|The artifact to mock|Any
results|The result to return|LazyExpr (required)
### Description

Mock a plugin.


