---
title: starl
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Compile a starlark code block - returns a module usable in VQL

  Starl allows python like code to be used with VQL. This helps when
  we need some small functions with more complex needs. We can use a
  more powerful language to create small functions to transform
  certain fields etc.

  ### Example

  In the following example we define a Starl code block and compile
  it into a module. VQL code can then reference any functions
  defined within it directly.

  ```vql
  LET MyCode <= starl(code='''
  load("math.star", "math")

  def Foo(X):
    return math.sin(X)

  ''')

  SELECT MyCode.Foo(X=32)
  FROM scope()
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/starlark.go#L460" source_label="vql/tools/starlark.go:460" >}}

Arg | Description | Type
----|-------------|-----
code|The body of the starlark code.|string (required)
key|If set use this key to cache the Starlark code block.|string
globals|Dictionary of values to feed into Starlark environment|Any
### Description

Compile a starlark code block - returns a module usable in VQL

Starl allows python like code to be used with VQL. This helps when
we need some small functions with more complex needs. We can use a
more powerful language to create small functions to transform
certain fields etc.

### Example

In the following example we define a Starl code block and compile
it into a module. VQL code can then reference any functions
defined within it directly.

```vql
LET MyCode <= starl(code='''
load("math.star", "math")

def Foo(X):
  return math.sin(X)

''')

SELECT MyCode.Foo(X=32)
FROM scope()
```


