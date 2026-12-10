---
menutitle: "MCP Server"
title: "Connecting AI clients with MCP"
date: 2026-12-10
last_reviewed: 2026-12-10
draft: false
weight: 20
summary: |
  Let AI clients such as Claude Code and Claude Desktop search clients,
  read artifacts and results, and start collections through the
  `velociraptor mcp` command.
description: |
  Let AI clients such as Claude Code and Claude Desktop search clients,
  read artifacts and results, and start collections through the
  `velociraptor mcp` command.
---

The Model Context Protocol (MCP) is a standard way for AI clients to
call tools. The `velociraptor mcp` command is an MCP server that lets
an AI client work with your Velociraptor deployment: find clients,
read artifact definitions, look through collections and their results,
and, if you allow it, start and cancel collections.

It works with any MCP client that can start a local server, such as
Claude Code, Claude Desktop or Visual Studio Code.

> [!WARNING] A model acts with the permissions you give it
> Everything an AI client does through `velociraptor mcp` runs as an
> API user, with that user's permissions. Give it only the permissions
> it needs, and read
> [API client security](/docs/deployment/security/#api-client-security)
> before you expose the API to other machines.
>
> Collection results are data from endpoints, and an attacker who
> controls an endpoint can write text meant to steer the model. Review
> what the model proposes before you approve a collection.

## How it works

`velociraptor mcp` is a thin layer over the
[Velociraptor API](/docs/server_automation/server_api/). It runs on
the same machine as the AI client, which starts it and talks to it over
stdin and stdout. Each tool call becomes one or more API calls, made
with an API client config.

```mermaid
flowchart LR
    A["AI client<br/>(Claude Code, Claude Desktop)"] -- "MCP over<br/>stdin/stdout" --> M["velociraptor mcp"]
    M -- "gRPC API<br/>(mutual TLS)" --> S["Velociraptor server"]
    S --> C["Clients"]
```

Because every call goes through the API:

* The server checks the API user's permissions on every call, so the
  model can do exactly what its API user can do and nothing more.
* Collections the model starts are recorded in the server's audit log
  (`Server.Audit.Logs`) under the API user's name.
* If the server stops answering, `velociraptor mcp` reconnects on its
  own when it comes back.

`velociraptor mcp` only runs with an API client config. Unlike some
other commands, it does not run with a server config as the superuser.

## Tools

The tools are grouped in tiers. The read tier is always on; other tiers
are turned on with `--enable`.

| Tier | Enabled by | Tools | Permissions needed |
|---|---|---|---|
| Read | always | `find_clients`, `get_client`, `list_artifacts`, `get_artifact`, `list_collections`, `get_collection`, `get_results` | `reader` role |
| Collect | `--enable collect` | `collect_artifact`, `cancel_collection` | `reader` role plus `collect_client` |

Some guards apply to the collect tier:

* `collect_artifact` refuses unknown artifacts, unknown clients and
  unknown parameters.
* It also refuses an artifact meant for a different operating system
  than the client's. The model can set `force` to run it anyway, but
  then the AI client asks you to confirm. If the AI client can't ask,
  or you decline, nothing is collected. The
  `--force_without_confirmation` flag skips the question and is meant
  only for unattended agents.
* Each collection the model starts is limited in rows, upload size,
  time and endpoint CPU, as set by the `--collect_*` flags.
* `cancel_collection` refuses a collection that has already finished.

Replies are kept under `--reply_bytes` so a large result doesn't flood
the model's context. The model pages through results and can ask for
just the columns it needs.

## Setting up

### 1. Create an API user

Give each person or automated agent their own API user with only the
permissions it needs. On the server, create the API client config:

```sh
velociraptor --config server.config.yaml config api_client \
    --name mcp-alice --role reader mcp-alice.api.yaml
```

To let this user start collections, also grant `collect_client`:

```sh
velociraptor --config server.config.yaml acl grant mcp-alice \
    '{"collect_client": true}' --merge
```

Check the result with `acl show mcp-alice`. It should list
`read_results`, plus `collect_client` if you granted it, and nothing
else. Don't use the `investigator` or `administrator` roles for an AI
client: they allow far more, such as starting hunts and running any
VQL.

> [!CAUTION]
> The `.api.yaml` file holds a private key. Treat it like a password:
> keep it readable only by its owner and never put it in source
> control, chat or shared drives.

To take access away, remove the user's permissions:

```sh
velociraptor --config server.config.yaml acl grant mcp-alice '{}'
```

### 2. Make sure the API is reachable

The API listens on `127.0.0.1:8001` by default, and
`config api_client` writes that address into the API client config.

* **AI client on the server itself:** nothing to change.
* **AI client on another machine**, such as an analyst's laptop:
  expose the API as described in
  [Protecting the API](/docs/server_automation/server_api/#protecting-the-api),
  restart the server, then create the API client config after that
  change so it carries the right address.

  ```yaml {filename="server.config.yaml"}
  API:
    hostname: vr.example.com
    bind_address: 0.0.0.0
    bind_port: 8001
  ```

  Check the API client config with
  `grep api_connection_string mcp-alice.api.yaml`. It should show
  `vr.example.com:8001`, not `127.0.0.1:8001`. Only allow port 8001
  from networks you trust.

### 3. Connect the AI client

The AI client starts `velociraptor mcp` itself when a session begins,
so you never run it by hand. Use absolute paths and the same
Velociraptor version as the server. Leave out `--enable collect` for a
read-only user.

{{< tabs >}}
{{% tab name="Claude Code" %}}

```sh
claude mcp add velociraptor --scope user -- /path/to/velociraptor \
    --api_config /path/to/mcp-alice.api.yaml mcp \
    --enable collect --log /path/to/mcp-calls.log
```

{{% /tab %}}
{{% tab name="Claude Desktop and other clients" %}}

Add a local (stdio) server to the client's configuration file, then
restart the client completely.

```json
{
  "mcpServers": {
    "velociraptor": {
      "command": "/path/to/velociraptor",
      "args": ["--api_config", "/path/to/mcp-alice.api.yaml",
               "mcp", "--enable", "collect",
               "--log", "/path/to/mcp-calls.log"]
    }
  }
}
```

On Windows, double the backslashes in paths, for example
`"C:\\Tools\\velociraptor.exe"`.

{{% /tab %}}
{{< /tabs >}}

In the AI client's tool permissions, you can let the read tools run
without asking. Keep `collect_artifact` and `cancel_collection` set to
ask every time.

### 4. Check that it works

Ask the model "Which Velociraptor clients can you see?". It should call
`find_clients`, and the call should appear in the `--log` file.

| Symptom | Likely cause | Fix |
|---|---|---|
| Every call fails with a connection error | The API client config points at `127.0.0.1:8001` from another machine, or the port is blocked | See step 2 |
| The AI client shows the server as failed at start | A relative path, a Velociraptor binary without the `mcp` command, or a file that isn't an API client config | Run the configured command in a terminal to see the error |
| `PermissionDenied` mentioning `COLLECT_CLIENT` | `--enable collect` without the `collect_client` permission | Grant the permission, or leave out `--enable collect` |
| "no answer from the Velociraptor server" | The server was busy or unreachable for `--call_timeout` seconds | Check the server; `velociraptor mcp` reconnects on its own |

## Flags

| Flag | Default | Meaning |
|---|---|---|
| `--enable` | none | Tiers to turn on besides read: `collect` |
| `--log` | none | Write one JSON line per tool call to this file |
| `--collect_max_rows` | 10000 | Row limit for each collection the model starts |
| `--collect_max_upload` | 104857600 | Upload limit in bytes for each collection |
| `--collect_timeout` | 600 | Seconds before a collection is stopped |
| `--collect_cpu_limit` | 50 | Endpoint CPU limit, in percent |
| `--reply_bytes` | 24576 | Largest reply sent to the model, in bytes |
| `--page_rows` | 200 | Most rows in one page of results |
| `--call_timeout` | 60 | Seconds before a tool call with no answer from the server fails |
| `--force_without_confirmation` | off | Let `force` run without asking the user; only for unattended agents |

## Auditing

There are two records of what a model did:

* The `--log` file has one JSON line per tool call, with the API user,
  the tool, its arguments, how long it took, the reply size and any
  error. Standard output carries the MCP protocol, so this log always
  goes to a file.
* The server's audit log records each collection the model starts or
  cancels, under the API user's name. View them on the **Server
  Events** screen under `Server.Audit.Logs`, or query the last day of
  them from a notebook:

  ```vql
  SELECT * FROM source(artifact="Server.Audit.Logs",
                       start_time=now() - 86400)
  WHERE principal =~ "^mcp-"
  ```
