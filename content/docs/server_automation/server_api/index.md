---
menutitle: "Server API"
title: The Velociraptor API
date: 2021-06-30T12:31:08Z
draft: false
weight: 10
description: |
  Velociraptor can be fully controlled by external programs using the
  Velociraptor API. In this page you will learn how to connect to the
  server using the API and control it using a Python script to schedule
  collections on hosts and retrieve the results of those collections.
---

Velociraptor can be fully controlled by external programs using the
Velociraptor API. In this page you will learn how to connect to the
server using the API and control it using a Python script to schedule
collections on hosts and retrieve the results of those collections.

> [!WARNING] API Security is complicated!
> Connecting an external program to Velociraptor via the API can enable
> a SOAR-like workflow, automating the launching and reading or
> artifact data.
>
> This can increase the attack surface of the system, as compromise of
> the API keys can enable an attacker to act on the Velociraptor server
> with the permissions given to the key.
>
> Please, be aware of the implications of allowing automated collection on
> endpoints and review the information in
> [API client security](/docs/deployment/security/#api-client-security)
> and
> [Artifact Security](/docs/artifacts/security/) carefully.

## Why an API?

Modern threat detection and DFIR work consists of many different products and
tools all working together. In reality Velociraptor is just a part of a larger
ecosystem consisting of network detections, SIEM or other tools. It is therefore
important to ensure that Velociraptor integrates well with other tools.

Generally there are two main requirements for Velociraptor integration:

1. Velociraptor can itself control other systems. This can be achieved
   using VQL and the execve() or http_client() plugins (See [Extending VQL](/docs/vql/extending_vql/) for an example)

2. Velociraptor can be controlled by external tools. This allows
   external tools to enrich and automate Velociraptor using an
   external API

## API Server

The Velociraptor API is exposed over a streaming gRPC server. The gRPC
protocol allows encrypted and streaming communications between API
clients (i.e. calling external programs) and Velociraptor itself.

The communication is encrypted and protected using mutual certificate
authentication verified by the built in Velociraptor CA. This means
that callers are identified by their client certificates which must be
issued by the Velociraptor CA.

![The Velociraptor API communications](api_comms.svg)

The Velociraptor API itself is very simple, yet extremely powerful! It
simply exposes a method called `Query`. Callers are able to run
arbitrary VQL queries and stream the results over the single API call.

Only the methods in the `API` service of
[pyvelociraptor's `api.proto`](https://github.com/Velocidex/pyvelociraptor/blob/master/pyvelociraptor/api.proto)
are supported for external programs: `Query`, `VFSGetBuffer` and
`PushEvents`. The server's other gRPC methods, including `LSP` (see
[Checking a query before running it](#checking-a-query-before-running-it)),
are used by the GUI and can change between releases. To work in
another org, set `org_id` in the request (`VQLCollectorArgs` for
`Query`).

Since VQL allows for many tasks, from server administration, post
processing of collection results and scheduling of new collections,
the API is extremely flexible and powerful.

> [!NOTE] Why not a REST API?
> Many users ask us about a REST API for Velociraptor. Why do we choose
> gRPC rather than REST?
>
> Actually Velociraptor does have a REST API as well, which is used
> internally by the GUI. However, that API is not considered public or
> stable, and we discourage users from using it.
>
> The gRPC API is geared towards usage by an external program which is
> not a browser and needs to operate without human interaction.
>
> 1. The REST API requires an `Oauth2` authentication flow. This is
>    inherently a user based flow (which requires a browser) making it
>    complicated to implement for automated scripts. In contrast the
>    gRPC API only requires a certificate to connect, making it ideal
>    for automated scripts.
>
> 2. The gRPC API is streaming! This means that a query on the server
>    can start to feed data immediately and remain connected until the
>    query is complete. In fact, the gRPC API supports event queries
>    which never terminate. This is not possible to do with the REST API
>    since there is no state in the API itself.
>
> For further comparison between the gRPC API and HTTP API see [Compare
> gRPC services with HTTP
> APIs](https://learn.microsoft.com/en-us/aspnet/core/grpc/comparison?view=aspnetcore-10.0).

### Protecting the API

The API is extremely powerful so it must be protected! The whole point
of an API is to allow a client program (written in any language) to
interact with Velociraptor. Since we use certificates to authenticate
callers, the client program must present a certificate as part of its
connection (This mechanism is built into gRPC).

The server can mint a certificate for the client program to use. This
allows it to authenticate and establish a TLS connection with the API
server.


By default the API server only listens on 127.0.0.1 - this allows
scripts on the local machine to call into the API, but if you want to
use an external caller you can change the server's configuration file
by setting the `bind_address` field under the `API` section to
`0.0.0.0` allowing the API to bind on all interfaces. Following is the
relevant excerpt from the configuration file.

```yaml {filename="server.config.yaml"}
API:
  hostname: www.example.com
  bind_address: 0.0.0.0
  bind_port: 8001
  bind_scheme: tcp
  pinned_gw_name: GRPC_GW
```

After this change the server will report on the logs that the API
server is now listening on all interfaces.

```text
[INFO] 2021-11-07T01:57:26+10:00 Starting gRPC API server on 0.0.0.0:8001
```

### Creating an API client configuration

You can create a new client api config file which includes a client certificate
that allows the client program to identify itself with the server. The server
will verify that the certificate is signed by the Velociraptor CA prior to
accepting connections. The produced YAML file contains private keys, public
certificates, the CA's certificate, and connection parameters.

###### Example

```
$ velociraptor --config server.config.yaml config api_client --name Mike --role api,investigator api.config.yaml
```

This command can be broken into:
1. `--config server.config.yaml`: load the server config which contains
   the CA private keys needed to sign a new minted certificate. This also allows
   the CLI command to create a new user in the server's datastore.

2. `config api_client`: generate an api_client configuration, including client
   certificate.

3. `--name Mike`: Certificates represent user identities. The name of the
   certificate will be used to identify the caller and enforce ACLs on it. If
   the user does not exist then it will be created in the datastore and the
   server will need to be restarted for it to recognize the new user.

4. `--role api,investigator`: This option also assigns roles to the new
   identity. Roles are used to test permissions of what the caller may do. If
   `--role` is specified then the user will be created on the server if it does
   not already exist. In the example above the user is granted the `api` role,
   which is required for API queries and event watching, and the `investigator`
   role, which allows the client to collect artifacts and perform other actions.
   Separate roles with commas and no spaces. The `administrator` role does not
   include `api`; without `api`, even an administrator is refused by the API
   `Query` endpoint.

The API connection string included in the API config is constructed from the
values `API.hostname` and `API.bindaddress` in the server configuration, so you
should ensure that these are set correctly before generating the API config
file.

#### Managing API roles

The Velociraptor GUI contains a
[User Management screen](/docs/gui/user_management/)
where you can inspect all issued API users as well as GUI users. There is
inherently no difference between API users and GUI users other than the fact
that API users are authenticated with certificates.

![User Management](user_management.png)

The API client certificate is valid for 1 year. Before expiry you should create
a new API client configuration file, containing a new client certificate, to
avoid being impacted by the certificate expiry.

##### Granting roles

An API user needs the `api` role to run queries or watch events. The API client
also needs roles that grant the permissions for its actions. The roles and
permissions should be appropriate for your specific use
case. `administrator` alone is not enough for API queries; it does not grant
`api`. Note that the `administrator` role is very powerful and we recommend that
external programs NOT be given this role. Instead, determine what permission the
external program needs and select the least-privilege role for it.


##### Inspecting roles

At any time you can inspect the roles given to the user using the `acl show`
command.

```
$ velociraptor --config server.config.yaml acl show bob@local
{"roles":["administrator","api"]}
```

Or you can view the roles and effective permissions in the GUI's
[User Management screen](/docs/gui/user_management/#change-roles-and-permissions):

![User Management > Roles and Permissions](viewing_acls.png)

Or you can query the roles using VQL:

```vql
SELECT * FROM gui_users() WHERE name = "bob@local"
```

##### Changing roles

Roles can be easily added or removed in the GUI's
[User Management screen](/docs/gui/user_management/#change-roles-and-permissions).

On the command line you can change the permissions of an existing
user by granting a different role using the `acl grant` command. The `acl grant`
command _replaces_ the existing roles - it does not add to them.

```
$ velociraptor --config server.config.yaml acl grant Mike --role investigator,api
```

Note that role changes made from the CLI require a service restart. You
will see a message recommending this after running the `acl grant` command.
Changes made in the GUI or VQL do not require a service restart.

##### Removing roles

If an API client's credentials are compromised you can remove all its roles
using the `acl grant` command. This prevents the credentials from being used on
the server at all.

```
$ velociraptor --config server.config.yaml acl grant Mike --role ""
```

In the GUI this can be achieved by deselecting all roles from the user in all
orgs.

## Using the built-in API client

Although we provide a separate Python API client, which is described
below, you don't have to use a powerful language like Python to
interact with the Velociraptor API: The Velociraptor binary includes
an API client as one of it's utility functions.

This makes it possible to run standalone API queries on the command
line, or to wrap these queries in shell scripts (for example Bash or
PowerShell) to orchestrate more complex API interactions. In such
scripts, the queries can be constructed and the results processed by
other tools and automation logic.

The Velociraptor CLI offers [the `query` command](/docs/cli/commands/query/)
which allows you to run any VQL query. When used with the
`--api_config` (or `-a`) flag, it uses the API configuration file to
connect and authenticate to the API server first and then submit the
query. This means that the query:
- runs on the server via the API if the flag is used.
- runs locally (not using the API) if the flag is _not_ used.

Running VQL queries through the API is equivalent to running them in a
[notebook](/docs/notebooks/) or via a server artifact on
the server.

###### Example

```
velociraptor --api_config api.config.yaml query "SELECT * FROM info()" --format jsonl | jq
```

![Using the built-in API client](query_api_client.svg)


For additional examples please see the sections below. Although these
use Python, the queries would be the same if used with the CLI client.

## Using the Python bindings

The Velociraptor API uses gRPC which is an open source, high performance RPC
protocol compatible with many languages. The Velociraptor team officially
supports Python through the
[pyvelociraptor project](https://github.com/Velocidex/pyvelociraptor),
but since gRPC is very portable, API clients can be implemented in
many other languages, for example C++, Rust, Java, etc. The built-in
API client described in the previous section is implemented in the Go
language, since it is part of the Velociraptor binary.

### Installing the Python bindings

For python we always recommend a virtual environment and
Python 3. Once you have Python3 installed, simply install the
pyvelociraptor package using pip.

```
pip install pyvelociraptor
```

In order to connect to the gRPC port, check the connection string
setting in the api configuration file. If you want to connect to the
api from a different host you will need to update the connection
string to include the correct IP address or hostname.

```yaml {filename="api.config.yaml"}
api_connection_string: www.example.com:8001
name: Mike
```

To test the API connection you can use the `pyvelociraptor`
commandline tool (which was installed via pip above). Let's run a
simple query:

```sh
$ pyvelociraptor --config api_client.yaml  "SELECT * FROM info()"
Sun Nov  7 02:16:44 2021: vql: Starting query execution.
Sun Nov  7 02:16:44 2021: vql: Time 0: Test: Sending response part 0 415 B (1 rows).
[{'Hostname': 'devbox', 'Uptime': 1290254, 'BootTime': 1634925150, 'Procs': 410, 'OS': 'linux', 'Platform': 'ubuntu', 'PlatformFamily': 'debian', 'PlatformVersion': '21.04', 'KernelVersion': '5.11.0-37-generic', 'VirtualizationSystem': '', 'VirtualizationRole': '', 'HostID': '4e7cbddb-e949-4fb9-876a-f4e3e85c9eb4', 'Exe': '/usr/local/bin/velociraptor.bin', 'Fqdn': 'devbox', 'Architecture': 'amd64'}]
Sun Nov  7 02:16:44 2021: vql: Query Stats: {"RowsScanned":1,"PluginsCalled":1,"FunctionsCalled":0,"ProtocolSearch":0,"ScopeCopy":4}
```

The above query uses the api config file to load the correct key
material then sends the query over the network to the API port,
forwarding the resulting query logs and result set to print them on
the console.

The example is just a
[sample python program](https://github.com/Velocidex/pyvelociraptor/blob/master/pyvelociraptor/client_example.py)
which you can modify as required.

### Passing data to API calls

The API supports sending a VQL query to the server for
execution. While it is possible to embed hard coded strings and values
in the VQL query itself, this is often not convenient or safe to do.

For example, consider the following query (line breaks added for
readability):

```sh
$ velociraptor --api_config api_client.yaml  query "SELECT hunt(
  artifacts='Generic.Detection.Yara.Glob',
  spec=dict(`Generic.Detection.Yara.Glob`=dict(YaraRule='''rule x { ... }''')))
FROM scope()"
```

This query embeds the Yara Rule inside the VQL query itself. However,
this is fragile and error prone. The rule may include quotes and
special characters which will be misinterpreted by the VQL engine.

This is the classic `SQL Injection` problem, where data embedded
inside the query can change the meaning of the query. Just like in
SQL, VQL injection can pose a security risk for API calls. Therefore
data should never be interpolated directly into a VQL API query.

The safest and most robust option is to pass the data in an external
variable and simply refer to the variable in the VQL query
itself. When the API call is made, we can send `VQL Environment
Variables` to the query. These strings are added to the VQL scope
prior to executing the query.

```sh
$ velociraptor --api_config api_client.yaml  query "SELECT hunt(
  artifacts='Generic.Detection.Yara.Glob',
  spec=dict(`Generic.Detection.Yara.Glob`=dict(YaraRule=MyYaraRule)))
FROM scope()" --env MyYaraRule="rule x {....}"
```

The above passes the yara rule into the `MyYaraRule` variable which
will be populated in the VQL scope prior to execution. The query then
can refer to the variable by name.

By removing variable data from the query it is possible to have a
constant query (e.g. in a file). We can also expand the contents of an
external rule file into the env command (e.g. using bash file
expansions), avoiding the need to type the rule on the command line:

```sh
$ velociraptor --api_config api_client.yaml query
  -f "/path/to/start_query.vql" --env MyYaraRule="$(</path/to/rules.yara)"
```

In the above example, the query is stored as a file (because it does
not change from call to call). The content of the rules file is also
expanded into the `YaraRule` env variable which can be accessed in the
query.

## Checking a query before running it

Besides `Query`, the API has an `LSP` method that serves the VQL
language server. Its `ValidateOp` operation checks a query without
running it, using the same checks the server applies to artifacts. It
reports:

* syntax errors, with their line and column
* unknown plugins, functions and artifacts
* unknown arguments, and required arguments that are missing

This is useful for programs that write VQL, such as AI agents, which
can fix a query before sending it to `Query` instead of waiting for it
to fail. The call needs the `READ_RESULTS` permission, which the
`reader` role has, and the server keeps nothing between calls.

Send an `LSPRequest` with `operation` set to `ValidateOp` and `json`
set to a JSON object with the query in `text`:

```json
{"text": "SELECT * FROM info()"}
```

The `json` field of the response holds a list of
[LSP diagnostics](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#diagnostic).
A valid query, like the one above, returns an empty list:

```json
[]
```

A query with mistakes returns one diagnostic for each. For example,
this query uses `glob=` where the `glob()` plugin expects `globs=`:

```json
{"text": "SELECT OSPath FROM glob(glob='/etc/*')"}
```

It returns two errors, an unknown argument and a missing required one:

| `range.start` | `severity` | `message` |
|---|---|---|
| line 0, character 24 | 1 | `(1,25) invalid_arg: Invalid arg glob for plugin glob()` |
| line 0, character 19 | 1 | `(1,20) required_arg_missing: While calling plugin glob(), required arg globs is not provided` |

In `range`, lines and characters count from zero; the position at the
start of the message counts from one. A `severity` of 1 is an error.

The `LSP` gRPC method is private: the `velociraptor lsp` command uses
it to reach the server, and it can change between releases. The
supported way to use the language server is to run that command with
an API client config. It speaks the standard Language Server Protocol
on stdin and stdout (or on a TCP port with `--port`) and forwards each
request to the server:

```text
editor --(LSP)--> velociraptor --api_config api_client.yaml lsp --(gRPC LSP)--> server
```


## Schedule an artifact collection

Since VQL is already a powerful and flexible language, we do not need
any other API handlers to be exposed. In the following section we
discuss how VQL can be used to schedule a collection on a client, and
relay back the results as a typical example of using the API to
control Velociraptor artifact collections.

The trick here is that scheduling a collection on a client in
Velociraptor is asynchronous. This makes sense because the client may
not even be online at the moment. Scheduling a collection simply
returns a `flow_id` by which we can reference the flow to check on its
status later.

For this example, say we want to schedule a `Generic.Client.Info`
collection. We will start off by calling the `collect_client()` VQL
function which returns the flow id of the new collection.

```vql
LET collection <= collect_client(
    client_id='C.cdbd59efbda14627',
    artifacts='Generic.Client.Info', env=dict())
```

We can not access the flow's results immediately though because it
might take a few seconds for the client to actually respond. Therefore
we need to wait for the flow to complete.

Velociraptor has a server eventing framework that allows VQL to watch
for changes in server state using the `watch_monitoring()`
plugin. This plugin is an event plugin (i.e. it blocks and simply
returns rows as events occur).

In this example we simply wish to wait until the flow we launched
above is complete. When flows complete, an event is sent on the
`System.Flow.Completion` event queue. You can watch this to be
notified of flows completing

```
LET _ <= SELECT * FROM watch_monitoring(artifact='System.Flow.Completion')
WHERE FlowId = collection.flow_id
LIMIT 1
```

The above query simply begins watching the queue and each flow that is
completed on the system will send an event to the query. We are
looking for a specific flow though which was stored in the
`collection` variable above. Therefore we filter the events by the
WHERE condition.  Finally we wish to quit the query once a single row
is found so we specify a LIMIT of 1 row.

> [!NOTE] Waiting for a query
> Note the `LET _ <=` statement. This tells VQL to materialize the query
> and store the result in a dummy variable. This statement causes VQL to
> pause and wait for the query to complete before evaluating the next
> query.
>
> See [Materialized LET expressions](/docs/vql/fundamentals/#materialized-let-expressions)
> for more about this.

After this query exits we know the collection is complete. This may
take a few seconds if the machine is online or it could take days or
week (or even eternity) to wait for the machine to come back online.

The final step is to read the results of the collection. We can do so
in VQL using the `source()` plugin. This plugin reads collected json
result sets from the server and returns them row by row.

```vql
SELECT * FROM source(
   client_id=collection.request.client_id,
   flow_id=collection.flow_id,
   artifact='Generic.Client.Info/BasicInformation')
```

Note that if an artifact contains multiple sources we need to specify
the exact source we want using the full notation `artifact
name/artifact source`

## Putting it all together

We can string all these queries together (note VQL does not require ; at the end of a statement like SQL).

```sh
$ pyvelociraptor --config api_client.yaml  "LET collection <= collect_client(client_id='C.cdc70ff1039db48a', artifacts='Generic.Client.Info', env=dict())   LET _ <= SELECT * FROM watch_monitoring(artifact='System.Flow.Completion') WHERE FlowId = collection.flow_id LIMIT 1  SELECT * FROM source(client_id=collection.request.client_id, flow_id=collection.flow_id,artifact='Generic.Client.Info/BasicInformation')"

Sun Nov  7 11:32:29 2021: vql: Starting query execution.
Sun Nov  7 11:32:29 2021: vql: Time 0: Test: Sending response part 0 334 B (1 rows).
[{'Name': 'velociraptor', 'BuildTime': '2021-11-07T01:49:52+10:00', 'Labels': None, 'Hostname': 'DESKTOP-BTI2T9T', 'OS': 'windows', 'Architecture': 'amd64', 'Platform': 'Microsoft Windows 10 Enterprise Evaluation', 'PlatformVersion': '10.0.19041 Build 19041', 'KernelVersion': '10.0.19041 Build 19041', 'Fqdn': 'DESKTOP-BTI2T9T', 'ADDomain': 'WORKGROUP'}]
Sun Nov  7 11:32:29 2021: vql: Query Stats: {"RowsScanned":2,"PluginsCalled":2,"FunctionsCalled":2,"ProtocolSearch":0,"ScopeCopy":9}
```

> [!NOTE] Triggering external code based on server events
> The above query demonstrates a common use case for the API - notifying
> an external script of an event occurring on the server. For example
> external python scripts can be notified when a specific artifact is
> collected, inspect its results, and upload them to further processing
> to an external system or escalate alerts for example.
>
> The API connection will simply block until an event occurs allowing
> you to create a fully automated pipeline based off Velociraptor
> collections, hunts etc.
>
> The pyvelociraptor GitHub repo contains
> [several examples](https://github.com/Velocidex/pyvelociraptor/tree/master/pyvelociraptor)
> demonstrating how to perform common tasks.
