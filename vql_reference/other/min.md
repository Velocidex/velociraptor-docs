# min



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/functions/aggregates.go#L220" source_label="functions/aggregates.go:220" >}}

Arg | Description | Type
----|-------------|-----
item||LazyExpr (required)
### Description

Finds the smallest item in the aggregate.

It is only meaningful in a group by query.

### Example

The following query lists all the processes and shows the smallest
bash pid of all bash processes.

```vql
SELECT Name, min(items=Pid) as SmallestPid from pslist() Where Name =~ 'bash' group by Name
```



