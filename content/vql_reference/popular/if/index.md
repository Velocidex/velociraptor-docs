---
title: if
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Conditional execution of query

  This function evaluates a condition. Note that the values used in the
  `then` or `else` clause should be queries which are evaluated lazily.

  These values may be expressions that involve stored queries
  (i.e. queries stored using the `LET` keyword). These queries will
  not be evaluated if they are not needed.

  This allows a query to cheaply branch. For example, if a parameter is
  given, then perform hash or upload to the server. See the
  `Windows.Search.FileFinder` for an example of how `if()` is used.

  NOTE: Unlike the VQL function variant of `if()`, when the values
  provided to the `then` or `else` parameters are expressions which
  are **not** queries, they are converted to queries by
  materializing them. This will cause those to be evaluated
  immediately before calling the if() plugin.

  For example:
  ```vql
  SELECT * FROM if(condition=FALSE, then=log(message="I ran!"))
  ```

  Will evaluate the log message despite the condition being
  FALSE. This happens because Velociraptor will convert the function
  call into a materialized query before passing it to the if()
  plugin.

  The correct way to call the if() plugin is with queries:
  ```vql
  SELECT * FROM if(condition=FALSE,
  then={
     SELECT log(message="I ran!") FROM scope()
  })
  ```

  Or use stored queries

  ```vql
  LET LogQuery = SELECT log(message="I ran!") FROM scope()

  SELECT * FROM if(condition=FALSE, then=LogQuery)
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/functions/if.go#L25" source_label="functions/if.go:25" >}}

Arg | Description | Type
----|-------------|-----
condition||Any (required)
then||types.LazyAny
else||types.LazyAny
### Description

Conditional execution of query

This function evaluates a condition. Note that the values used in the
`then` or `else` clause are evaluated lazily. They may be expressions
that involve stored queries (i.e. queries stored using the `LET`
keyword). These queries will not be evaluated if they are not needed.

This allows a query to cheaply branch. For example, if a parameter is
given, then perform hash or upload to the server.




{{< vql-meta type="Plugin" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/plugins/if.go#L49" source_label="plugins/if.go:49" >}}

Arg | Description | Type
----|-------------|-----
condition||Any (required)
then||StoredQuery (required)
else||StoredQuery
### Description

Conditional execution of query

This function evaluates a condition. Note that the values used in the
`then` or `else` clause should be queries which are evaluated lazily.

These values may be expressions that involve stored queries
(i.e. queries stored using the `LET` keyword). These queries will
not be evaluated if they are not needed.

This allows a query to cheaply branch. For example, if a parameter is
given, then perform hash or upload to the server. See the
`Windows.Search.FileFinder` for an example of how `if()` is used.

NOTE: Unlike the VQL function variant of `if()`, when the values
provided to the `then` or `else` parameters are expressions which
are **not** queries, they are converted to queries by
materializing them. This will cause those to be evaluated
immediately before calling the if() plugin.

For example:
```vql
SELECT * FROM if(condition=FALSE, then=log(message="I ran!"))
```

Will evaluate the log message despite the condition being
FALSE. This happens because Velociraptor will convert the function
call into a materialized query before passing it to the if()
plugin.

The correct way to call the if() plugin is with queries:
```vql
SELECT * FROM if(condition=FALSE,
then={
   SELECT log(message="I ran!") FROM scope()
})
```

Or use stored queries

```vql
LET LogQuery = SELECT log(message="I ran!") FROM scope()

SELECT * FROM if(condition=FALSE, then=LogQuery)
```


