# Generic.Detection.Athar.Listeners

Fingerprints the TCP services listening on this endpoint with
[Athar](https://github.com/Athar-HQ/Athar) service-fingerprint rules, and
says which process (and container) serves each one.

For every listening socket, the artifact sends one `GET /` from the
endpoint itself to the bound address (retrying over HTTPS when the reply
looks like TLS), fetches the favicon of services that answered, builds an
Athar event (`http.status_code`, `http.title`, `http.body`,
`http.body_sha256`, `http.headers.<name>`, `http.favicon.md5|sha256`) and
matches the rules with Velociraptor's built-in `sigma()` engine. A network scanner
sees the service; this also sees the binary, user, command line and
container behind it, services bound to loopback only, and whether the
socket is reachable beyond the host.

### Results

- Rule hits: `Rule`, `Author`, `Identifies`, `Confidence`, `Extracted`,
  plus the listener (`BindIP`, `Port`, `Exposure`), the probe (`ProbedUrl`,
  `Probe`, `Status`, `Title`, `Server`), `Process` and `Container`.
- `AlsoUnmatched=Y` adds every listener that answered HTTP without a
  match, and `(probe failed)` rows for listeners that did not answer HTTP,
  with the reason in `Probe` (e.g. "client certificate required",
  "not HTTP") and the raw error in `ProbeError`, and `(not probed)` rows
  for listeners left out on purpose (e.g. "Windows RPC service").

### Coverage

This version supports 234 of the 318 Athar rules in its rule set; 20 of them send extra requests and only match with `CustomProbes=Y`. Not supported yet:

- 35 rules that fingerprint non-HTTP services (raw banners)
- 25 rules that use TLS certificate or handshake details
- 23 rules that use `mmh3` favicon hashes
- 1 rule that uses an `mmh3` body hash

Work on more is under way: raw banners can use netcat(); TLS certificate details and `mmh3` hashes need new Velociraptor capabilities.

No match means that no *supported* rule matched, not that the service is unknown to Athar. Use `AlsoUnmatched=Y` to review every service that answered.

### Attribution

The rules come from the [Athar project](https://github.com/Athar-HQ/Athar)
and are written by their individual authors. They are licensed under the
[Detection Rule License (DRL) 1.1](https://github.com/Athar-HQ/Athar/blob/main/LICENSE.Detection.Rules.md).
They are converted for Velociraptor's `sigma()` engine without changing
what they match, and every hit names the rule's author in the `Author`
column, as the license requires.

The embedded rules remain licensed under the DRL 1.1 and are available
directly from the Athar project; the artifact's VQL is contributed under
the Artifact Exchange's license.

Rule set: [Athar-HQ/Athar@54b3bb1](https://github.com/Athar-HQ/Athar/commit/54b3bb1) (2026-12-07). Converted with `athar2vr`.

### Notes

- **Redirects.** On builds whose `http_client()` supports
  `disable_redirects` (version 4+), probes record the first response, as
  Athar specifies, so redirect-based rules can match. Older builds follow
  redirects, and those rules will not match. `FollowRedirects=Y` forces the
  old behavior.
- **Favicons.** The icon comes from the page's first
  `<link rel="icon">` on the same service, or `/favicon.ico`, as the Athar
  scanner does: one extra request per service that answered. Turn it off
  with `FaviconHashes=N`. Icons inlined as non-base64 `data:` URIs are
  fetched from `/favicon.ico` instead.
- **Custom probes.** Some rules need responses to extra requests, such as
  `GET /login` or `GET /version`. Like `athar scan -probes`, they are only
  sent with `CustomProbes=Y`, which sends each distinct request (about 30)
  once to every service that answered HTTP. Without it those rules never
  match.
- **Listeners that never answer.** `http_client()` waits for the
  client's connection timeout (300 seconds by default) on a listener that
  accepts a connection and stays silent. Windows has many: its RPC
  endpoints. `SkipWindowsRpc` (on by default) leaves those out, and
  `ExcludeProcessRegex` can leave out others; with `AlsoUnmatched=Y` they
  are listed as `(not probed)`. Other silent listeners still cost the full
  timeout each, five at a time.
- **Processes.** Process details come from `pslist()`, or from `ps` on
  older macOS builds that lack it.
- **Failed probes and the collection status.** `http_client()` logs
  failed probes. A TLS alert from the other side (e.g. `remote error: tls:
  certificate required` from a service that requires a client
  certificate) matches Velociraptor's error pattern, so the collection is
  marked as failed although its results are complete. To keep the log
  lines without the alert, set this in the server config. It applies to
  all client collections and only exempts TLS alerts sent by the remote
  side:

  ```yaml
  Frontend:
    collection_error_regex: '(?i)(Error:(\s*$|\s*[^\st]|\s*t[^l]|\s*tl[^s])|Symbol.+?not found|Expecting a path arg type, not|Field.+?is required|Unexpected arg)'
  ```


---

````yaml
name: Generic.Detection.Athar.Listeners
author: Wes Lambert - @therealwlambert
description: |
  Fingerprints the TCP services listening on this endpoint with
  [Athar](https://github.com/Athar-HQ/Athar) service-fingerprint rules, and
  says which process (and container) serves each one.

  For every listening socket, the artifact sends one `GET /` from the
  endpoint itself to the bound address (retrying over HTTPS when the reply
  looks like TLS), fetches the favicon of services that answered, builds an
  Athar event (`http.status_code`, `http.title`, `http.body`,
  `http.body_sha256`, `http.headers.<name>`, `http.favicon.md5|sha256`) and
  matches the rules with Velociraptor's built-in `sigma()` engine. A network scanner
  sees the service; this also sees the binary, user, command line and
  container behind it, services bound to loopback only, and whether the
  socket is reachable beyond the host.

  ### Results

  - Rule hits: `Rule`, `Author`, `Identifies`, `Confidence`, `Extracted`,
    plus the listener (`BindIP`, `Port`, `Exposure`), the probe (`ProbedUrl`,
    `Probe`, `Status`, `Title`, `Server`), `Process` and `Container`.
  - `AlsoUnmatched=Y` adds every listener that answered HTTP without a
    match, and `(probe failed)` rows for listeners that did not answer HTTP,
    with the reason in `Probe` (e.g. "client certificate required",
    "not HTTP") and the raw error in `ProbeError`, and `(not probed)` rows
    for listeners left out on purpose (e.g. "Windows RPC service").

  ### Coverage

  This version supports 234 of the 318 Athar rules in its rule set; 20 of them send extra requests and only match with `CustomProbes=Y`. Not supported yet:

  - 35 rules that fingerprint non-HTTP services (raw banners)
  - 25 rules that use TLS certificate or handshake details
  - 23 rules that use `mmh3` favicon hashes
  - 1 rule that uses an `mmh3` body hash

  Work on more is under way: raw banners can use netcat(); TLS certificate details and `mmh3` hashes need new Velociraptor capabilities.

  No match means that no *supported* rule matched, not that the service is unknown to Athar. Use `AlsoUnmatched=Y` to review every service that answered.

  ### Attribution

  The rules come from the [Athar project](https://github.com/Athar-HQ/Athar)
  and are written by their individual authors. They are licensed under the
  [Detection Rule License (DRL) 1.1](https://github.com/Athar-HQ/Athar/blob/main/LICENSE.Detection.Rules.md).
  They are converted for Velociraptor's `sigma()` engine without changing
  what they match, and every hit names the rule's author in the `Author`
  column, as the license requires.

  The embedded rules remain licensed under the DRL 1.1 and are available
  directly from the Athar project; the artifact's VQL is contributed under
  the Artifact Exchange's license.

  Rule set: [Athar-HQ/Athar@54b3bb1](https://github.com/Athar-HQ/Athar/commit/54b3bb1) (2026-12-07). Converted with `athar2vr`.

  ### Notes

  - **Redirects.** On builds whose `http_client()` supports
    `disable_redirects` (version 4+), probes record the first response, as
    Athar specifies, so redirect-based rules can match. Older builds follow
    redirects, and those rules will not match. `FollowRedirects=Y` forces the
    old behavior.
  - **Favicons.** The icon comes from the page's first
    `<link rel="icon">` on the same service, or `/favicon.ico`, as the Athar
    scanner does: one extra request per service that answered. Turn it off
    with `FaviconHashes=N`. Icons inlined as non-base64 `data:` URIs are
    fetched from `/favicon.ico` instead.
  - **Custom probes.** Some rules need responses to extra requests, such as
    `GET /login` or `GET /version`. Like `athar scan -probes`, they are only
    sent with `CustomProbes=Y`, which sends each distinct request (about 30)
    once to every service that answered HTTP. Without it those rules never
    match.
  - **Listeners that never answer.** `http_client()` waits for the
    client's connection timeout (300 seconds by default) on a listener that
    accepts a connection and stays silent. Windows has many: its RPC
    endpoints. `SkipWindowsRpc` (on by default) leaves those out, and
    `ExcludeProcessRegex` can leave out others; with `AlsoUnmatched=Y` they
    are listed as `(not probed)`. Other silent listeners still cost the full
    timeout each, five at a time.
  - **Processes.** Process details come from `pslist()`, or from `ps` on
    older macOS builds that lack it.
  - **Failed probes and the collection status.** `http_client()` logs
    failed probes. A TLS alert from the other side (e.g. `remote error: tls:
    certificate required` from a service that requires a client
    certificate) matches Velociraptor's error pattern, so the collection is
    marked as failed although its results are complete. To keep the log
    lines without the alert, set this in the server config. It applies to
    all client collections and only exempts TLS alerts sent by the remote
    side:

    ```yaml
    Frontend:
      collection_error_regex: '(?i)(Error:(\s*$|\s*[^\st]|\s*t[^l]|\s*tl[^s])|Symbol.+?not found|Expecting a path arg type, not|Field.+?is required|Unexpected arg)'
    ```

reference:
  - https://github.com/Athar-HQ/Athar
  - https://github.com/Athar-HQ/Athar/blob/main/LICENSE.Detection.Rules.md

type: CLIENT

parameters:
  - name: PortRegex
    description: Only probe listening ports matching this regex.
    type: regex
    default: .
  - name: ExcludePortRegex
    description: Never probe these ports.
    type: regex
    default: ^(22|53|88|135|137|138|139|389|445|636|3389|5353)$
  - name: SkipWindowsRpc
    description: |
      On Windows, do not probe listeners that only speak RPC: `lsass`,
      `wininit`, `services`, `spoolsv` and `mqsvc`, and `svchost` on the dynamic RPC ports
      (49152-65535). They accept a connection and never answer, so each probe
      would wait for the full connection timeout. Web services on Windows run
      through HTTP.sys and show up as System, so they are still probed.
    type: bool
    default: Y
  - name: ExcludeProcessRegex
    description: "Never probe listeners owned by processes whose name matches this regex, for example `(?i)^sqlservr\\.exe$`."
    type: regex
    default: ""
  - name: ProbeHTTPS
    description: Retry over HTTPS when the plain HTTP probe fails or is told to use TLS.
    type: bool
    default: Y
  - name: FollowRedirects
    description: Follow redirects even when http_client() can stop at the first response.
    type: bool
  - name: FaviconHashes
    description: Fetch each answering service's favicon and hash it (one extra request per service).
    type: bool
    default: Y
  - name: CustomProbes
    description: |
      Also send the extra requests some rules declare (GET of paths such as
      /login or /version), each once per service that answered HTTP. Off by
      default, as in the Athar scanner; rules that need them never match without.
    type: bool
  - name: UserAgent
    default: athar
  - name: AlsoUnmatched
    description: |
      Also emit listeners that answered HTTP but matched no rule, listeners
      whose probe failed, with the reason in Probe (e.g. "client certificate
      required", "not HTTP") and the raw error in ProbeError, and listeners
      that were not probed (SkipWindowsRpc, ExcludeProcessRegex).
    type: bool
  - name: ContainerAttribution
    description: |
      Map listeners to Docker/Podman containers through the engine API
      (published ports), and on Linux through /proc/<pid>/cgroup (host
      networking). Without this, published ports belong to docker-proxy /
      com.docker.backend rather than the container that serves them.
    type: bool
    default: Y
  - name: DockerSocketGlobs
    description: Container engine API sockets to query (Docker Engine API compatible).
    type: csv
    default: |
      Glob
      /var/run/docker.sock
      /private/var/run/docker.sock
      /run/docker.sock
      /Users/*/.docker/run/docker.sock
      /home/*/.docker/desktop/docker.sock
      /run/user/*/docker.sock
      /run/podman/podman.sock
  - name: SelfTest
    description: "Run the rules' Athar test cases through sigma(). This build does not include them; use the full build from `athar2vr`."
    type: bool
  - name: Debug
    type: bool
  - name: AtharRules
    type: hidden
    description: Rewritten Sigma rules, separated by '---' (generated by athar2vr.py).
    default: |
      title: AI Infrastructure - Agent Zero web interface
      id: 5a3f3af9-3ca6-409d-bd62-c845d9951c31
      status: experimental
      description: Detects the Agent Zero console or login page by its exact title and a
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re:
          - (?is)^Agent Zero$
          - (?is)^Login - Agent Zero$
          http.body|contains:
          - href="public/favicon.svg"
          - href="/public/favicon.svg"
        condition: selection
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Chainlit Application Default Open Graph URL
      id: 38376ff6-7448-46a2-90b0-4aa8b51a411f
      status: experimental
      description: Detects chat applications built with Chainlit, an open-source Python
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_meta:
          http.body|contains: <meta property="og:url" content="https://github.com/Chainlit/chainlit">
        condition: selection_meta
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Chroma server trace header
      id: dd2e00c3-b429-45bf-b507-9a47563f08ff
      status: experimental
      description: Detects the HTTP server of Chroma, the open-source vector database behind
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_header:
          http.headers.chroma-trace-id|re: (?s)^.*$
        condition: selection_header
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - ComfyUI Frontend Title
      id: db68c4de-04e1-44a2-89e3-525b6f64e83f
      status: experimental
      description: Detects ComfyUI, a node-based diffusion interface, by the default title
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^ComfyUI$
        condition: selection_title
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Flowise Console Title
      id: 1f240fd4-7504-48e0-b917-533ab958680e
      status: experimental
      description: Detects Flowise, a drag-and-drop UI for building LLM flows, by the console
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Flowise - Build AI Agents, Visually$
        condition: selection_title
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Gradio Application Config Script
      id: 753ad791-8772-480f-9970-145c2bda7daa
      status: experimental
      description: Detects web applications built with Gradio, the open-source Python library
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_config:
          http.body|contains: window.gradio_config = {
        condition: selection_config
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Hermes Agent web interface
      id: 364183c0-da72-4e0c-9602-516dcc1c06a3
      status: experimental
      description: Detects the Hermes Agent dashboard by its exact page title and the SHA-256
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^Hermes Agent - Dashboard$
          http.favicon.sha256|re: (?is)^a5765ffc24a7f1f149ffe0732e2a67e78d3fb578f563271de7ad19aa188fda7a$
        condition: selection
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Jupyter server redirect
      id: 4b0269ae-d2b5-4122-ab32-36039dfbc366
      status: experimental
      description: Detects a Jupyter Notebook or JupyterLab server by the 302 answer to GET /
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code: 302
          http.headers.location|re:
          - (?is)^/tree\?$
          - (?is)^/lab\?$
          http.headers.server|startswith: TornadoServer/
        condition: selection_redirect
      level: medium
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Langflow Frontend Title
      id: 2ec45079-5546-4c06-8e56-817f679e9b73
      status: experimental
      description: Detects Langflow, a visual framework for building multi-agent and RAG
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Langflow$
        condition: selection_title
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - LiteLLM proxy
      id: d2a72771-48a3-48c6-80e8-e1af686a8030
      status: experimental
      description: Detects the LiteLLM proxy, an open-source gateway that puts one
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^LiteLLM API - Swagger UI$
        condition: selection_title
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - MLflow tracking server
      id: 175102cb-1fc4-4edf-b532-0082cec1f0fc
      status: experimental
      description: Detects the web interface of an MLflow tracking server, the open-source
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^MLflow$
          http.body|contains: mlflow-ui-container
        condition: selection_page
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Ollama Root Response
      id: 6ed497ce-494a-4e71-a673-c2c45907f24c
      status: experimental
      description: Detects the Ollama inference server, a local HTTP API for running LLMs, by
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body|re: (?is)^Ollama is running$
        condition: selection_body
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Open WebUI Frontend Title
      id: d0bdda00-c452-4c1c-b1e8-1c008e70c11c
      status: experimental
      description: Detects Open WebUI, a self-hosted web interface for LLMs that is often used
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Open WebUI$
        condition: selection_title
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Optuna Dashboard Page
      id: 973984ab-82bd-4288-a8c0-8ffcf959926f
      status: experimental
      description: Detects Optuna Dashboard, the web interface of the Optuna hyperparameter
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code: 302
          http.headers.location|endswith: /dashboard
        selection_dashboard:
          probes.pdfdcfc2d5dab.http.status_code: 200
          probes.pdfdcfc2d5dab.http.title|re: (?is)^Optuna Dashboard$
        condition: selection_redirect and selection_dashboard
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Arize Phoenix Version Header
      id: a66dcd74-d979-40ec-87ea-e7c25d386481
      status: experimental
      description: Detects Arize Phoenix, an open-source observability platform for LLM
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_header:
          http.headers.x-phoenix-server-version|re: (?s)^.*$
        condition: selection_header
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Qdrant
      id: 147b7ea6-36a6-4625-b6b3-552f2e7afae9
      status: experimental
      description: Detects Qdrant, an open-source vector database used for semantic search and
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_root:
          http.body|startswith: '{"title":"qdrant - vector search engine"'
        condition: selection_root
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - Streamlit Application Shell Page
      id: 2f1fc95f-b979-424a-b3a4-fe0acf38525f
      status: experimental
      description: Detects web applications built with Streamlit, the open-source Python
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Streamlit$
          http.body|contains: Streamlit Inc.
        condition: selection_page
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: AI Infrastructure - TensorBoard
      id: 23a2e482-3547-464a-8dd3-2b38d681ddc0
      status: experimental
      description: Detects TensorBoard, the visualisation dashboard of TensorFlow also used
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^TensorBoard$
          http.body|contains: <meta name="tb-relative-root"
        condition: selection_page
      level: high
      tags:
      - category.ai-infrastructure
      ---
      title: C2 - AdaptixC2 Default 404 Page
      id: fac9cf6d-d211-424d-a609-156add00174b
      status: experimental
      description: Detects AdaptixC2 teamservers and HTTP listeners by the default 404 page
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_hash:
          http.body_sha256|re: (?is)^464816fd640d5bdd848e7c4340f378f873c406c641d9d6c1477c4d83ddbdacf2$
        selection_title:
          http.title|re: (?is)^ERROR 404 - Nothing Found$
        selection_heading:
          http.body|contains: <h1 class="cover-heading">ERROR 404 - PAGE NOT FOUND</h1>
        condition: selection_hash or (selection_title and selection_heading)
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - AdaptixC2 landing page
      id: e792dfb1-23de-443f-9a4d-d18f32853fc8
      status: experimental
      description: Detects the landing page of AdaptixC2, an extensible post-exploitation
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re: (?is)^af98111ef3078ab381b276c64d8c1bcd9e6a9bd1534ea10c57b716763fe86941$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - AdaptixC2 teamserver header
      id: ebea8631-b237-4b58-b35c-b5e075cd4901
      status: experimental
      description: Detects the default AdaptixC2 teamserver Server header. The server profile
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_header:
          http.headers.server|re: (?is)^AdaptixC2$
        condition: selection_header
      level: high
      tags:
      - category.c2
      ---
      title: C2 - AirStrike Web Interface
      id: b876d764-6761-460a-a6a4-69b8a414753e
      status: experimental
      description: Detects the stock AirStrike web frontend. The frontend serves its shipped React
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^AirStrike$
          http.body|contains|all:
          - content="AirStrike"
          - /static/js/main.1de9c8bd.js
        condition: selection_page
      level: high
      tags:
      - category.c2
      ---
      title: C2 - Ares RAT Server Header
      id: eefa9292-88e8-4f9c-9704-5ff49f4e435e
      status: experimental
      description: Detects the web server of Ares, an open-source Python remote access tool,
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|re: (?is)^Ares$
        condition: selection_server
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - BabySh4rk Web Console
      id: faaa05a4-fd4b-4bb2-819d-9dc065769b8e
      status: experimental
      description: Detects the BabySh4rk Flask console in the UnkL4b/BabyShark project. The
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^BabySh4rk$
          http.body|contains|all:
          - http-equiv="refresh" content="10"
          - /bootswatch/4.3.1/lux/bootstrap.min.css
        condition: selection_page
      level: high
      tags:
      - category.c2
      ---
      title: C2 - BeaverTail Payload Download Endpoint
      id: a0411509-a2e2-4aec-b7d3-f7b1fb0d6b11
      status: experimental
      description: Detects BeaverTail payload servers, used in North Korean fake job
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_download:
          probes.p7ba493e25f2b.http.status_code: 200
          probes.p7ba493e25f2b.http.headers.content-disposition|contains: filename="p.zip"
        condition: selection_download
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - C3 WebController
      id: 984c6a34-94c3-4290-a349-4b6ddf52c027
      status: experimental
      description: Detects the reviewed C3 WebController distribution. Its short browser title also
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^c3$
          http.body|contains|all:
          - but c3 doesn't work properly without JavaScript enabled
          - /js/app.d2696140.js
        condition: selection_page
      level: high
      tags:
      - category.c2
      ---
      title: C2 - MITRE Caldera web interface
      id: 2e53604b-3cd7-497c-9ac5-b7fccc0d25c4
      status: experimental
      description: Detects the web interface of MITRE Caldera, an open-source adversary
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Magma \| Caldera$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - CaptiveCrunch Blue Team Dashboard authentication realm
      id: 8e80c19c-9221-4d5f-ba82-bb54f83822e0
      status: experimental
      description: Detects the HTTP Basic realm "Blue Team Dashboard" observed by @Syndikalist
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_realm:
          http.headers.www-authenticate|startswith: Basic realm="Blue Team Dashboard"
        condition: selection_realm
      level: medium
      tags:
      - category.c2
      ---
      title: C2 - CHAOS RAT Web Page Hash
      id: a7cd4448-2b01-430c-8c2d-2a7f792f8e4b
      status: experimental
      description: Detects the web interface of CHAOS, an open-source Go remote access tool,
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re: (?is)^b78ec7d301f2d25c974800c136c583b7b5a25ec5ec13dbf04cae9817fa8045aa$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Covenant web console title
      id: 4f4b26f6-d8e1-4b3a-ac98-617b47946c79
      status: experimental
      description: Detects the Covenant web console by the exact title "Covenant" together with
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Covenant$
          http.headers.server|re: (?is)^Kestrel$
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - CyberC2 panel title
      id: a1947bd2-8c59-4d6b-96c0-6166b9eff33e
      status: experimental
      description: Detects the web panel of CyberC2, a command-and-control framework, by a page
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|contains: CyberC2 - Command & Control
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Deimos C2 Web Interface
      id: 5bd50e15-ccc9-4354-82dc-c01a778a1a9e
      status: experimental
      description: Detects the compiled Deimos C2 operator interface at the server root. This covers
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Deimos C2$
          http.body|contains|all:
          - href="/favicon.png"
          - /js/unauthorized.
          - href=/apple-icon.png
        condition: selection_page
      level: high
      tags:
      - category.c2
      ---
      title: C2 - DesRedTeam favicon
      id: 4d33b3e5-4926-477e-98e7-67d0d388d13d
      status: experimental
      description: Detects panels of DesRedTeam, a red-team platform with an integrated C2
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^e2f62688c9f991cad61d62137999d4f1f0d49fb297166c9c6c8b288fa606bb29$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - DesRedTeam and DesShell title
      id: 9e45ff08-9728-490d-91f0-07fb11e813e3
      status: experimental
      description: Detects DesRedTeam, a red-team platform with an integrated DesShell C2, by
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
        - http.title|re: (?is)^DesRedTeam$
        - http.title|contains: 登录 - DesShell
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Empire Listener Default Page Hash
      id: fc6371a3-448f-4d2e-9669-772eb3052a82
      status: experimental
      description: Detects Empire, the open-source post-exploitation framework, by the
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re: (?is)^e2b93e26a115d641baaca4f652db4bc64d5cac5c7479a6d4d1d08673fb410305$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - FPSpy Million OK Response
      id: 2cee71a4-24c8-4eb7-ac4a-cf373307101b
      status: experimental
      description: Detects FPSpy servers, a Kimsuky backdoor, by a page whose whole body is
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body|re: (?s)^Million OK !!!!$
        condition: selection_body
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - FudgeC2 web interface
      id: b6538b75-c9c2-4fb5-a90e-664ec4d0d28b
      status: experimental
      description: Detects the FudgeC2 login page by its title, product heading and branded
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^FudgeC2$
          http.body|contains|all:
          - <h2>FudgeC2</h2>
          - /images/fudge.png
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Hak5 Cloud C2 favicon
      id: ff17e481-1db9-4fb0-9c47-897ad74d6795
      status: experimental
      description: Detects Hak5 Cloud C2, the server that manages Hak5 implants, by the MD5 of
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.md5|re: (?is)^57f501d6fee2fdb024795abbdb750ad5$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Hak5 Cloud C2 page hashes
      id: 23c7d901-184f-42be-9de5-82be4c9e0cd2
      status: experimental
      description: Detects the Hak5 Cloud C2 landing page by the SHA-256 of the page body,
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body_sha256|re:
          - (?is)^231f850bab2ab756238ec7cbb735754807e130f55df9372220cfa2145aa2397d$
          - (?is)^e44ede0890d5baf4805a34185e65a28c5cfd53052b080ba72026d69445f636a8$
          - (?is)^e9fd968b026e008fb928498ad0dff4e3ad094ff674b8fc39d31fb75aa3a16af2$
          - (?is)^5740925e5d95c895c23c63865975682756342a212829948c085c7676f8e3db35$
          - (?is)^ae046e373993140119157173e488ab5da820420f2d57e21a6860c81660fe02c7$
        condition: selection_body
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Hak5 Cloud C2 title
      id: 7b08f1f6-01cb-4d9f-b751-cbedcd5d0b9a
      status: experimental
      description: Detects the login page of Hak5 Cloud C2, which manages Hak5 implants
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|contains: Hak5 Cloud
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - HardHatC2 web interface
      id: cf5b2806-2b7f-4dd0-84a7-ef62199f3fea
      status: experimental
      description: Detects the HardHatC2 web client by its project-specific stylesheet and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.body|contains|all:
          - href="HardHatC2Client.styles.css"
          - src="_framework/blazor.server.js"
        condition: selection
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Havoc X-Havoc Response Header
      id: 27595477-b49f-44a3-9756-615d901a836f
      status: experimental
      description: 'Detects the Havoc C2 teamserver by the header "X-Havoc: true", a default in'
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_header:
          http.headers.x-havoc|re: (?is)^true$
        condition: selection_header
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Incalmo API root
      id: 60cefd89-9fb7-47f8-9012-abf4380ad5a1
      status: experimental
      description: Detects the Incalmo C2 API by its successful JSON response to GET / and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.status_code: 200
          http.headers.content-type|startswith: application/json
          http.body|re: '"message"\s*:\s*"Incalmo C2 Server API"'
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - L3MON Manager login page
      id: 7783e943-f9c8-410c-a68c-ecbdfeea2d2d
      status: experimental
      description: Detects the stock L3MON Android RAT panel by its root redirect and the
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_root:
          http.status_code: 302
          http.headers.location|re: (?is)^/login$
        selection_login:
          probes.pfa1f8f92b2e0.http.title|re: (?is)^L3MON Manager$
          probes.pfa1f8f92b2e0.http.status_code: 200
        condition: selection_root and selection_login
      level: high
      tags:
      - category.c2
      ---
      title: C2 - L3MON Manager panel title
      id: fc55ad37-4c8b-4e22-90d8-0f8d335c2b3d
      status: experimental
      description: Detects the L3MON Android RAT management panel by the title in its shared
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^L3MON Manager$
        condition: selection_title
      level: high
      tags:
      - category.c2
      ---
      title: C2 - Moobot Page Hash
      id: fd884258-e59f-410f-bac3-cc372f7f08e6
      status: experimental
      description: Detects Moobot, a Mirai-based botnet, by the SHA-256 of the page its
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re: (?is)^15b31cc80975c3e4c19dc9badf5a93d03c71de6dc8828f787bd1560478bdc1e3$
        condition: selection_page
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Mythic Favicon
      id: 0b299c38-4bb5-453a-a1d2-17d32ff08355
      status: experimental
      description: Detects the Mythic C2 web interface by the SHA-256 of its favicon,
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^3cbf2084fe1733debe21f33511754191ed8f46268d1a8a122a29cccfc7c969f2$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Mythic default HTTP profile response headers
      id: 8786073d-c3ee-4c0a-9d9c-eab2f7963c97
      status: experimental
      description: Detects the stock Mythic HTTP C2 profile by its five response headers,
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_profile:
          http.headers.cache-control|re: (?is)^max-age=0, no-cache$
          http.headers.connection|re: (?is)^keep-alive$
          http.headers.content-type|re: (?is)^application/javascript; charset=utf-8$
          http.headers.pragma|re: (?is)^no-cache$
          http.headers.server|re: (?is)^NetDNA-cache/2\.2$
        condition: selection_profile
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Mythic web interface
      id: 8e604fca-1a94-4a7b-b8e5-47c642db298f
      status: experimental
      description: Detects the Mythic web login by a root redirect with a relative Location
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code:
          - 301
          - 302
          - 303
          - 307
          - 308
          http.headers.location|re: (?is)^/new/login$
        selection_login:
          probes.pfb914160f88a.http.status_code: 200
          probes.pfb914160f88a.http.title|contains: Mythic
        condition: selection_redirect and selection_login
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - NetSupport Gateway server header
      id: e8a938f9-33a0-44df-a8a2-160da5da4365
      status: experimental
      description: Detects NetSupport Manager gateways by a Server header that starts with
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|startswith: NetSupport Gateway/
        condition: selection_server
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.001
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Nighthawk C2 default response
      id: fde3a03b-7b5b-4d63-92b9-c0f5765baacf
      status: experimental
      description: Detects the default HTTP reply of Nighthawk C2 by four signals required
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.status_code: 404
          http.headers.x-test|re: (?is)^2$
          http.headers.server|re: (?is)^Apache$
          http.body_sha256|re: (?is)^d872e8e4176213ea84ebc76d8fb621c31b4ca116fd0a51258813e804fe110ca4$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - NimPlant listener server header
      id: 9f314d0a-9263-4cb9-b046-7f59b3369036
      status: experimental
      description: Detects the listener of NimPlant, an open-source C2 framework with implants
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|re: (?is)^NimPlant C2 Server$
        condition: selection_server
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Nuages Dashboard web interface
      id: 8a43eb3f-72e5-4763-9467-42c296834385
      status: experimental
      description: Detects the bundled Nuages operator dashboard by its title and JavaScript
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^Nuages Dashboard$
          http.body|contains|all:
          - /assets/index-b4X2jVg0.js
        condition: selection
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - ObsidianStrike C2 panel title
      id: fc832204-b877-4545-b45c-789f354a72ac
      status: experimental
      description: Detects the web panel of ObsidianStrike, a command-and-control framework, by
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|contains: ObsidianStrike C2
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - OctoC2 Operator Dashboard
      id: 32cf54cf-9929-4e88-b8d2-7fe7e00f7e57
      status: experimental
      description: Detects the separately served OctoC2 operator dashboard. The dashboard guide
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^OctoC2 — Operator Dashboard$
          http.body|contains|all:
          - JavaScript is required to run the operator dashboard
          - /favicon.svg
        condition: selection_page
      level: high
      tags:
      - category.c2
      ---
      title: C2 - Octopus stock listener page
      id: 31b44f85-38ec-4509-aa80-62e8f719502f
      status: experimental
      description: Detects the stock Octopus root response by its exact HTTP body SHA-256.
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.body_sha256|re: (?is)^26f76fcfac4b29f4508615d74244793cef02d7f3027e410fe192d96c05c52d1d$
        condition: selection
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Oyster backdoor page hash
      id: 5ae0d240-8cfb-450c-8b4d-7b0cc90811b2
      status: experimental
      description: Detects C2 servers of the Oyster (Broomstick) backdoor by the SHA-256 of a
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re: (?is)^f84b78e96fc74a902481247dc87434c5ce7b6130f0fa53ab5ba1f6fe1d50d377$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Pivot-C2 response body marker
      id: 86b90645-a9f3-4656-a568-f9d4a65911b2
      status: experimental
      description: Detects a Pivot-C2 listener by a response body containing the case-sensitive
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body|re: (?s)VxwFClQDHQQGFwROTWV
        condition: selection_body
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - PowerHub web interface
      id: 0b784669-b374-4f71-a863-80970011a3fb
      status: experimental
      description: Detects the PowerHub web interface by its title, bundled JavaScript path and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^PowerHub$
          http.body|contains|all:
          - src="/js/powerhub.js"
          - https://github.com/AdrianVollmer/PowerHub
        condition: selection
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Pyramid C2 default authentication headers
      id: 173a8891-f798-4d0a-a9a7-844fc11b2ee0
      status: experimental
      description: Detects Pyramid, a Python post-exploitation server used by a RansomHub
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_headers:
          http.headers.www-authenticate|re: (?is)^Basic realm="Demo Realm"$
          http.headers.server|startswith: BaseHTTP/
        condition: selection_headers
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - RansomHub Python C2 page
      id: 8a6691b3-8977-4da1-9266-c68752d6e99f
      status: experimental
      description: Detects the Python-based RansomHub C2 by the SHA-256 of the page body,
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re:
          - (?is)^537a7628eb1b2fe117c9081e65579397a4d9b63f227802cac4028f4c34e2b337$
          - (?is)^54477efe7ddfa471efdcc83f2e1ffb5687ac9dca2bc8a2b86b253cdbb5cb9c84$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Realm Tavern web interface
      id: f33ca1c2-2559-4082-8b45-cd5aecb0c9b6
      status: experimental
      description: Detects the Realm Tavern teamserver web interface by its exact title and the
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Realm - Red Team Engagement Platform$
          http.body|contains: content="Realm is a cross platform Red Team engagement platform with a focus on automation and reliability."
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - SectopRAT HTTP 404 With Wildcard Host Header
      id: 9af6fab1-80e3-4be5-8bca-6ec3ccf9eaf3
      status: experimental
      description: Detects SectopRAT (ArechClient2) HTTP listeners by their empty 404 from
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_404:
          http.status_code: 404
          http.headers.server|re: (?is)^Microsoft-HTTPAPI/2\.0$
          http.headers.host|re: '(?is)^\*:'
        condition: selection_404
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - SMOKEDHAM page hashes
      id: 9f1b7ca5-10a5-4598-b1e2-d28f99cff76c
      status: experimental
      description: Detects SMOKEDHAM infrastructure by the SHA-256 of the landing page body,
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re:
          - (?is)^a0fead5739855354638feb2b2c642862ef33a4c0b6eaf70e21b2ad9af73a81df$
          - (?is)^6bebf3ccd8629dff39e8c35832ce8f7d431d25bc68a47ab7ffb630e18bc09048$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Sovereign web console
      id: a4ae43a0-6a9e-4dd8-9b31-44abf896efc6
      status: experimental
      description: Detects the web console of Sovereign, an open-source C2 framework written in
      author: Pierre-Henri Pezier
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Sovereign - Professional Red Team C2 Framework$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Space X 1337 C2 login title
      id: 7a64aedc-42ca-4618-b618-71c637fb3bf3
      status: experimental
      description: Detects the login page of the Space X 1337 C2 by a title containing "SPACE X
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|contains: SPACE X 1337 Login
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Starkiller web interface
      id: afc0f562-7f90-477f-82e7-be603f947612
      status: experimental
      description: Detects the Starkiller operator interface for Empire by its exact title and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Starkiller$
          http.favicon.sha256|re: (?is)^9d84d8404b844a7b67fd75fc283f3882bd967df589f5b9808160897b0982a549$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Stratum C2 Web Interface
      id: 2bc631d4-c74e-4b42-a4f4-2b8943a14922
      status: experimental
      description: Detects the Stratum C2 operator web interface mounted at the origin root when the
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Stratum C2$
          http.body|contains|all:
          - alt="Stratum C2"
          - /js/vendor/ep-index.js
        condition: selection_page
      level: high
      tags:
      - category.c2
      ---
      title: C2 - Supershell C2 page
      id: b3246ad7-2e07-41bd-b341-2c24b2781969
      status: experimental
      description: Detects Supershell, a web-based reverse shell management platform, by a
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
        - http.title|startswith: 'Supershell - '
        - http.body_sha256|re: (?is)^21ec9c71669486c5b874b1be3b9c341133e83939fdbeefa2080df1b1703c4928$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Viper C2 favicon
      id: 96491f93-f87d-41bf-9ce7-9ff94e0ee8bd
      status: experimental
      description: Detects the Viper C2 platform by the MD5 of its favicon,
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.md5|re: (?is)^a7469955bff5e489d2270d9b389064e1$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Viper C2 title and landing page
      id: 7056bae7-3f81-44d9-b8e8-a36000bc8bb9
      status: experimental
      description: Detects Viper, a C2 platform, by the exact title "VIPER" together with the
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^VIPER$
          http.body_sha256|re: (?is)^771fb5f8203ca3b8c3a184ebc4347d5308fd75ad57895bc8fddebe7f355ef20a$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - VoidLink C2 Basic auth realm
      id: 73d03d7c-a3eb-40bb-a2aa-3d049771a823
      status: experimental
      description: Detects the C2 panel of VoidLink, a Linux cloud malware framework described
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_realm:
          http.headers.www-authenticate|re: (?is)^Basic realm="VoidLink C2", charset="UTF-8"$
        condition: selection_realm
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Vshell C2 favicon
      id: 578d04b2-3599-42e1-8b5e-6db5c369be48
      status: experimental
      description: Detects the Vshell C2 management panel by the SHA-256 of its favicon,
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^562982402c04a4549dbcf4ef8108ecf5b62be48bc285eee127f5445840e0c3e0$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: C2 - Vshell management panel
      id: 2030c78a-f142-42cb-92ba-f190b797296f
      status: experimental
      description: Detects the management panel of Vshell, a Chinese-language C2 framework, by
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body|contains: VShell 管理平台
        condition: selection_body
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.command_and_control
      - category.c2
      ---
      title: CMS - Wagtail Default Welcome Page
      id: fb2237c4-cdcd-4722-8ec2-ff07d3427b29
      status: experimental
      description: Detects the default welcome page of a newly created Wagtail site by the
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body|contains: Welcome to your new Wagtail site!
        condition: selection_page
      level: high
      tags:
      - category.cms
      ---
      title: Database - etcd Version Endpoint
      id: 0d7ca9cd-e9f7-4c58-ba5f-60bf9f0f751c
      status: experimental
      description: Detects the client port of etcd, the key-value store behind Kubernetes, by
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_root:
          http.status_code: 404
          http.body|startswith: 404 page not found
        selection_version:
          probes.p65e9f997aa10.http.status_code: 200
          probes.p65e9f997aa10.http.body|startswith: '{"etcdserver":"'
        condition: selection_root and selection_version
      level: high
      tags:
      - category.database
      ---
      title: Database - H2 Database Console Page
      id: b1e966d8-33cb-45b6-973f-9b157bc509d9
      status: experimental
      description: Detects the web console of the H2 Java database by the title "H2 Console"
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^H2 Console$
          http.body|contains: H2 Group
        condition: selection_page
      level: high
      tags:
      - category.database
      ---
      title: Database - Meilisearch Mini-Dashboard Title
      id: ddd656b2-95f6-499d-b445-f75f26886393
      status: experimental
      description: Detects the Meilisearch search engine in its default "development"
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Mini-dashboard \| Meilisearch$
        condition: selection_title
      level: high
      tags:
      - category.database
      ---
      title: Database - Meilisearch Production Status Document
      id: 17667883-7ec9-4d41-a65f-2a0baa1811ac
      status: experimental
      description: Detects the Meilisearch search engine outside its "development"
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_status:
          http.body|re: (?is)^\{"status":"Meilisearch is running"\}$
        condition: selection_status
      level: high
      tags:
      - category.database
      ---
      title: Database - PocketBase Health Endpoint
      id: 1563575a-1b72-4d52-93c5-6a9c7f3550bb
      status: experimental
      description: Detects PocketBase, an open-source backend with an embedded SQLite database
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_root:
          http.status_code: 404
          http.body|startswith: '{"data":{},"message":"File not found.","status":404}'
        selection_health:
          probes.p52500eaa195f.http.status_code: 200
          probes.p52500eaa195f.http.body|startswith: '{"message":"API is healthy."'
        condition: selection_root and selection_health
      level: high
      tags:
      - category.database
      ---
      title: Database - rqlite Version Header
      id: 35846ad6-8a58-49a3-8c25-11b3693a67df
      status: experimental
      description: Detects rqlite, an open-source distributed database built on SQLite, by the
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_header:
          http.headers.x-rqlite-version|re: (?s)^.*$
        condition: selection_header
      level: high
      tags:
      - category.database
      ---
      title: Database - VictoriaMetrics Single-Node Root Page
      id: 461c471a-219b-4569-8387-f0fe46eece74
      status: experimental
      description: Detects single-node VictoriaMetrics, an open-source time series database, by
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_root:
          http.body|startswith: <h2>Single-node VictoriaMetrics</h2>
        condition: selection_root
      level: high
      tags:
      - category.database
      ---
      title: Database - ZincSearch Version Header
      id: 97d53b83-5d6f-42cb-b584-1243a4d1f581
      status: experimental
      description: Detects ZincSearch, an open-source search engine with an
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_header:
          http.headers.zinc|re: (?s)^.*$
        condition: selection_header
      level: high
      tags:
      - category.database
      ---
      title: IoT - go2rtc Web Interface Title
      id: 8c9403a7-9f9b-4e3d-ac4f-a58b20846982
      status: experimental
      description: Detects go2rtc, an open-source camera streaming application, by the title
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^go2rtc$
        condition: selection_title
      level: high
      tags:
      - category.iot
      ---
      title: IoT - MediaMTX Server Header
      id: c344d0d3-efde-4ca1-a066-6b2a620503c5
      status: experimental
      description: Detects MediaMTX, an open-source live video server often placed in front of
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|re: (?is)^mediamtx$
        condition: selection_server
      level: high
      tags:
      - category.iot
      ---
      title: IoT - Node-RED Flow Editor Page
      id: 01a11152-09ba-4d4f-a8f9-c00233a4363d
      status: experimental
      description: Detects the Node-RED flow editor by its title "Node-RED" together with the
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Node-RED$
          http.body|contains: Copyright OpenJS Foundation and other contributors
        condition: selection_page
      level: high
      tags:
      - category.iot
      ---
      title: IoT - OctoPrint Login Page
      id: e799ac29-8fa7-4584-95bb-62c1702f7c12
      status: experimental
      description: 'Detects the OctoPrint 3D printer interface when it asks for a login: GET /'
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code: 302
          http.headers.location|contains|all:
          - /login
          - redirect=
        selection_login:
          probes.pdfcc16f46c91.http.status_code: 200
          probes.pdfcc16f46c91.http.title|re: (?is)^OctoPrint Login$
          probes.pdfcc16f46c91.http.body|contains: /static/js/login/login.js
        condition: selection_redirect and selection_login
      level: high
      tags:
      - category.iot
      ---
      title: IoT - OctoPrint Interface Version Attribute
      id: 1c0b5b18-b7a2-492f-bb75-e59e01f28417
      status: experimental
      description: Detects the OctoPrint 3D printer interface by the attribute
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_attribute:
          http.body|contains: <html data-octoprint-version="
        condition: selection_attribute
      level: high
      tags:
      - category.iot
      ---
      title: Malware Panel - Amatera Stealer Panel Title
      id: f41eeea2-39cc-4614-9813-0f14536037da
      status: experimental
      description: Detects the panel of Amatera Stealer by its page title, which is exactly
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Amatera App$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - Hades Ransomware User Control Panel
      id: 64fc9a08-e72c-4623-b685-d3473f2e4154
      status: experimental
      description: Detects the Hades ransomware user control panel by its page header
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_header:
          http.body|contains: <header>Hades - User Control Panel</header>
        condition: selection_header
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - HookBot panel favicon
      id: d41e34f9-918c-4fab-be87-d9dba2c615de
      status: experimental
      description: Detects the panel of the HookBot (Pegasus) Android banking trojan by the
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^b13b77f0b3d95c1146394ea855d915f189d3ea374179755cfb2ac47bfc8f306c$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - HookBot panel title
      id: c2042ef3-c32b-4ebf-9852-01624e012800
      status: experimental
      description: Detects the panel of the HookBot (Pegasus) Android banking trojan by the
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^HOOKBOT PANEL$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - Matanbuchus panel login title
      id: ee596078-f8e8-42ec-886f-14c3fe1572d2
      status: experimental
      description: Detects the login page of the Matanbuchus loader panel by a title of the
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: ^.*Matanbuchus - .*Login.*$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - Meduza Stealer panel favicon
      id: 2f784559-74d8-4ee1-838a-ac1ba6b62363
      status: experimental
      description: Detects the Meduza Stealer panel by the MD5 of its favicon,
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.md5|re: (?is)^e7a2bb050f7ec5ec2ba405400170a27d$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - Meduza Stealer panel title
      id: c96c41e8-5b82-4ee6-bce3-473fed22cc02
      status: experimental
      description: Detects the panel of the Meduza Stealer infostealer by its exact page title
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Meduza Stealer$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - StealC v2 panel page hash
      id: f87fcceb-1a9c-4e3b-8772-3b3625a76f99
      status: experimental
      description: Detects a panel of the StealC v2 infostealer by the SHA-256 of a page it
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re: (?is)^067b25c7c2e27041dc47a0a4564b56a6bbfdc41e5dd630dbf070fdada4dbff71$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - UnamWebPanel web interface
      id: 4a77a88a-eb08-470f-932d-2e5f287e5bc9
      status: experimental
      description: Detects the UnamWebPanel miner management login page by its published
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^Unam Web Panel - Login$
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Malware Panel - VPNBrute Panel Heading
      id: f6c5bf09-a10f-4a7e-b795-d8ded56895a2
      status: experimental
      description: Detects the panel of VPNBrute, a tool that brute-forces VPN gateway
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_heading:
          http.body|contains: VPN Brute <small class="fs-5
        condition: selection_heading
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.001
      - category.malware-panel
      ---
      title: Offensive Tool - 3proxy Web Administration Title
      id: da7d912c-a119-4919-8fa0-c841a1221f0f
      status: experimental
      description: Detects the web administration service of 3proxy, a small proxy server that
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^3proxy tiny proxy server configuration page$
        condition: selection_title
      level: high
      tags:
      - attack.command_and_control
      - attack.t1090
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - AgenticPentest web interface
      id: fe795d38-7078-48ef-a940-3fb88b02243a
      status: experimental
      description: Detects the AgenticPentest web interface by its exact title and scope
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^AgenticPentest · 团队作战工作台$
          http.body|contains|all:
          - /scope-editor.js
          - /check-applicability.js
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - AI-Infra-Guard favicon
      id: 3be4e2ac-2ea7-4891-9de2-523901901c28
      status: experimental
      description: Detects the console of Tencent's AI-Infra-Guard, an AI red-teaming and
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^1c2f5c97e23371796d06b04d50070011c629eb7ccb5f7d0dab67f99c4e137aa7$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - security-tool
      ---
      title: Agentic Offensive Framework - AI-Infra-Guard console page
      id: 55ed965a-9a38-4d54-955a-e74ad3355c88
      status: experimental
      description: Detects the console of Tencent's AI-Infra-Guard, an AI red-teaming and
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re: (?is)^19bc0c9515de8830dbd42aa7f7852923d71d2eec4ca788beb0b1865bdb637277$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - security-tool
      ---
      title: Agentic Offensive Framework - AIDA
      id: c2e4f1d2-122f-4d45-947f-44d4101e26e4
      status: experimental
      description: Detects the web dashboard of AIDA, an open-source platform for agent-driven
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^AIDA - AI-Driven Security Assessment$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - AIRecon web interface
      id: 713e712b-b442-4807-9a28-1419d0a86c50
      status: experimental
      description: Detects the AIRecon proxy by the product title and description in its
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          probes.p2a62b874ef44.http.status_code: 200
          probes.p2a62b874ef44.http.body|contains|all:
          - '"openapi"'
          - '"AIRecon Proxy"'
          - '"LLM + Docker Sandbox Bridge"'
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - AiScan-N web login
      id: 022b8f81-b229-4a17-ad37-4da83d67eb4e
      status: experimental
      description: Detects the default AiScan-N web login by its exact page title and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^登录 · AiScan-N Web$
          http.body|contains: placeholder="请输入 Web 访问密码"
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - AntiFox favicon (SHA-256)
      id: b9e34d85-8c0a-4c74-ace8-42503a16d8a1
      status: experimental
      description: Detects the AntiFox deployment of the ARTEX family by the SHA-256 of its
      author: Tomoki Murota (@reservoir-cmyk)
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^68e261808e123d7f33675acac8ca66132fcbc4e4c70a11c5b76487736b221c68$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - ARTEX (Basic auth)
      id: 5607d053-741c-4d83-9b38-5b3d48e91f45
      status: experimental
      description: Detects ARTEX deployments that protect the console with HTTP Basic
      author: Florian Roth
      logsource:
        product: athar
        service: http
      detection:
        selection_realm:
          http.headers.www-authenticate|re: (?is)^Basic realm="ARTEX", charset="UTF-8"$
        condition: selection_realm
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - ARTEX-CC web interface
      id: ddf104a8-a623-4d7b-8a08-d30f979f66a4
      status: experimental
      description: Detects the ARTEX-CC web interface by its exact title and pentest dashboard
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^ARTEX-CC$
          http.body|contains: content="ARTEX-CC pentest dashboard"
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - ARTEX frontend files
      id: a13d3b6f-cf60-4f55-965f-62462cdb8213
      status: experimental
      description: Detects the ARTEX family console by the SHA-256 of any one of its Next.js
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_file_css_4384baud_6ozc:
          probes.pef5153779a15.http.body_sha256|re:
          - (?is)^ff75f55ed6baeb22cee166fd7281a5f3b9243678b9b04ae41c8a84ae39cc02f5$
          - (?is)^37761e79441b9be7852117179316c4893cba3077be14e2dc293a4d87478576ce$
        selection_file_css_33cj8z03rhzhn:
          probes.pd4f874e5b423.http.body_sha256|re: (?is)^5ebb38600ac88894b633d8b3308adc11ed7de0ec441a3d3e4a881db91e240beb$
        selection_file_css_21_ph5otuqxv2:
          probes.p4f11573afeb7.http.body_sha256|re: (?is)^c455b9a8cfd0ea9223c9043053f9cf8cc83a6357e78b53800c989f7a6037ec42$
        selection_file_css_3ij6fl1kqv7_b:
          probes.p674eb7d10a35.http.body_sha256|re: (?is)^c4186f06f5b1c6a89e47736f5ef32d037917f52c3c6e6e5df0b54ec571373e77$
        selection_file_css_eba9231147484ecf:
          probes.p0a248b2de28c.http.body_sha256|re: (?is)^432281d1bc8715666a33ba779673f805b698d7a229b2fb2a0250eacca9855ceb$
        selection_file_css_2ks5kxw4iystr:
          probes.pce6521efd6f8.http.body_sha256|re: (?is)^c37a40193c02b10c9e6b71141b9cde1f132f1a0333fbeee0163da067d78fbd80$
        selection_file_css_2qc_y9g_62l:
          probes.p4c35f9fff657.http.body_sha256|re: (?is)^a0fae68213aa665c72567d817bbd26a44804d2226d5b12c7d0fe058c8f2a7a13$
        selection_file_css_0ssdcatqoq6i:
          probes.p33eda44790c7.http.body_sha256|re: (?is)^ae4102a077dab88ea88279cc154042314817d61f42f45c74197bbf1dbe345b3e$
        selection_file_css_3em9qoz6fv46y:
          probes.p7a53cefca793.http.body_sha256|re: (?is)^af647826f4b700eb191faa953eaa5dc7187477b5d2618ab168ad93fced8b633e$
        selection_file_css_1w2j12qeluzit:
          probes.pae832f255809.http.body_sha256|re: (?is)^152340f54a71398cc26063110e4cc7046a455390e951e32294e63661494e8a00$
        selection_file_css_3hq2fsi98ozj1:
          probes.pa6c9e14e1c80.http.body_sha256|re: (?is)^3ee4eaec891fa8173fdcbae159bf6c3ea3865ab67a22ca60c7fdc64e2281a097$
        condition: 1 of selection_file_*
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - ARTEX Access Gateway
      id: 23ab8a2b-8e69-4ea1-96df-cf0b09f0f931
      status: experimental
      description: Detects the ARTEX access gateway, which guards the console, by a 401
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_gateway:
          http.status_code: 401
          http.headers.www-authenticate|re: ^Basic[[:space:]]+realm="ARTEX Gateway"([[:space:]]*,|[[:space:]]*$)
        selection_server:
          http.headers.server|re: (?is)^artex-authd$
        condition: selection_gateway or selection_server
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - LLM-driven console
      id: 899dbe5b-73dd-442f-a20c-ef16c0c50020
      status: experimental
      description: Detects ARTEX family consoles by the phrase "LLM 驱动的自主渗透测试系统控制台"
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_meta:
          http.body|contains: LLM 驱动的自主渗透测试系统控制台
        condition: selection_meta
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - ARTEX family
      id: 0ce69e91-baee-4475-81ee-4b8eca1a6c3b
      status: experimental
      description: Detects the web console of the ARTEX family, an agentic offensive framework
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
        - http.title|contains:
          - 自主渗透测试控制台
          - 자율 침투 테스트 콘솔
          - Autonomous Penetration Testing Console
          - Console de teste de penetração autônomo
          - Консоль автономного пентеста
          - 自律型ペネトレーションテストコンソール
        - http.title|re:
          - (?is)^ARTEX v2 · Agent Security Workbench$
          - (?is)^ARTEX - Autonomous security assessment console$
          - (?is)^ARTEX - 自律型ペネトレーションテスト管理画面$
          - (?is)^ARTEX - Bảng điều khiển kiểm thử xâm nhập tự động$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - OPX
      id: 876d83c3-a599-42fe-910c-ba92eadaf833
      status: experimental
      description: Detects the OPX-branded deployment of the ARTEX family by three signals
      author: Florian Roth
      logsource:
        product: athar
        service: http
      detection:
        selection_ops_title:
          http.title|contains: 运维控制台
        selection_meta:
          http.body|contains: LLM 驱动的自主渗透测试系统控制台
        selection_brand:
          http.title|startswith: OPX
        condition: selection_ops_title and selection_meta and selection_brand
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - ARTEX redirect page
      id: 19787559-0b38-4e7c-af07-72ab7e2b0d58
      status: experimental
      description: Detects ARTEX deployments whose landing page is a short redirect page rather
      author: Florian Roth
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^artex$
        selection_refresh:
          http.body|contains: url=/function/tasks/
        condition: selection_title and selection_refresh
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - ARTEX (Basic auth, default realm)
      id: c58b581c-fe66-4a82-8f23-b03f36b7875d
      status: experimental
      description: Detects modified ARTEX deployments that hide the console behind HTTP Basic
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_401:
          http.status_code: 401
          http.headers.www-authenticate|re: (?is)^Basic realm="Restricted", charset="UTF-8"$
          http.headers.cache-control|re: (?is)^no-store$
          http.headers.content-type|startswith: application/json
          http.headers.content-length|re: (?is)^48$
        condition: selection_401
      level: low
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - ScopeWeaver
      id: c87c6a06-00af-4945-affd-853952295987
      status: experimental
      description: Detects the ScopeWeaver deployment of the ARTEX family, a public fork that
      author: Florian Roth
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|contains:
          - 自主渗透测试控制台
          - 자율 침투 테스트 콘솔
          - Autonomous Penetration Testing Console
          - Console de teste de penetração autônomo
          - Консоль автономного пентеста
        selection_brand:
          http.title|startswith: ScopeWeaver
        condition: selection_title and selection_brand
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - ARTEX stylesheets
      id: ec6bb4f5-737d-4a20-ad55-7054aa89cb41
      status: experimental
      description: Detects the ARTEX family console by the path of any one of its Next.js
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_stylesheet:
          http.body|contains:
          - /_next/static/chunks/4384baud_6ozc.css
          - /_next/static/chunks/33cj8z03rhzhn.css
          - /_next/static/chunks/21_ph5otuqxv2.css
          - /_next/static/chunks/3ij6fl1kqv7_b.css
          - /_next/static/css/eba9231147484ecf.css
          - /_next/static/chunks/2ks5kxw4iystr.css
          - /_next/static/chunks/2qc_y9g_-62l-.css
          - /_next/static/chunks/0ssdcatqoq6i-.css
          - /_next/static/chunks/3em9qoz6fv46y.css
          - /_next/static/chunks/1w2j12qeluzit.css
          - /_next/static/chunks/3hq2fsi98ozj1.css
        condition: selection_stylesheet
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - AutoCVE favicon (SHA-256)
      id: 206da0e5-28a6-4097-a575-d254d77469c3
      status: experimental
      description: Detects the interface of AutoCVE by the SHA-256 of its icon, the same icon
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^a805c431c4208b9bae3a273bc99320ede36aacec4b9f06b57c6a30779bee62b2$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - AutoCVE
      id: c5255fbb-590e-4389-a623-430763efd345
      status: experimental
      description: Detects the web interface of AutoCVE, an open-source agent-driven platform
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^AutoCVE$
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - BugTraceAI-WEB
      id: a99b91dd-d927-4bd5-bfc0-e264b24ae837
      status: experimental
      description: Detects the web workspace of BugTraceAI, an open-source penetration testing
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^BugTraceAI$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - Cairn upstream console
      id: 866ac0d1-5d94-4e8d-ab19-48eee9d7f04d
      status: experimental
      description: Detects upstream Cairn consoles by the Alpine.js attribute
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body|contains: x-data="cairnApp()"
        condition: selection_body
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - Cairn
      id: de0b1c3f-b9a8-43c7-9073-36b9f91c5a70
      status: experimental
      description: Detects the web console of a customised fork of Cairn, an open-source AI
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re:
          - (?is)^衍迹 · 自主探索工作台$
          - (?is)^衍迹 · 意图驱动推理工作台$
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Cairn English Console
      id: 937271ed-4180-442b-b5b5-fae9ef6128f4
      status: experimental
      description: Detects the English-titled Cairn release through its static icon URL and bundled
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Cairn$
          http.body|contains|all:
          - /static/favicon.svg
          - /static/vendor/cytoscape-klay.js
        condition: selection_page
      level: high
      tags:
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Chufeng Agent Core web interface
      id: 1d228a69-c115-422e-bf57-f7608b669a84
      status: experimental
      description: Detects the Chufeng Agent Core sign-in page, including its SecForge
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re:
          - (?is)^登录 · 楚锋 Agent Core$
          - (?is)^登录 · SecForge Agent Core$
          http.favicon.md5|re: (?is)^e950708bd28c548ca2ed251cb9780175$
        condition: selection
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Clearwing Web Interface
      id: 768cfb4b-5b03-40d4-9153-672e5f2a0dd1
      status: experimental
      description: Detects the Clearwing web UI served at the FastAPI root. The status element and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Clearwing$
          http.body|contains|all:
          - <h1>Clearwing</h1>
          - id="conn-status"
          - id="ops-panel"
        condition: selection_page
      level: high
      tags:
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - cyber-harness
      id: 27cf0803-0182-4cc3-9bac-dc726b33304f
      status: experimental
      description: Detects the web workbench of cyber-harness, an open-source agent runtime for
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_workbench:
          http.title|re: (?is)^Cyber$
          http.body|contains: cyber-theme
        condition: selection_workbench
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - CyberStrike web interface
      id: e071e3de-b440-497f-8500-2b47e37e8dec
      status: experimental
      description: Detects the CyberStrike web interface by its exact title and versioned
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^CyberStrike$
          http.body|contains|all:
          - href="/favicon-v3.svg"
          - content="Autonomous offensive security agent
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - CyberStrikeAI favicon (SHA-256)
      id: b25a0154-7e7c-463f-bd4e-14a6d8517d18
      status: experimental
      description: Detects CyberStrikeAI consoles by the SHA-256 of either complete stock
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re:
          - (?is)^483ddc84a99698971d21d4ac6eb6057fbedb575ab12d7cff51434b305665d4b7$
          - (?is)^6c57ce6b9753d33cbbf5909f649acc69255c3871c389ff659b8bb2ab9f95f9aa$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - CyberStrikeAI
      id: 2876eb4d-df28-4cf0-ac9a-7b831e1d5139
      status: experimental
      description: Detects the CyberStrikeAI web console by its exact product title or the
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re:
          - (?is)^CyberStrikeAI$
          - (?is)^CyberStrikeAI - 自主渗透测试平台$
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - CyberStrikeAI wordmark
      id: 45f674f9-c2dc-4e65-b075-78b764bbc680
      status: experimental
      description: Detects CyberStrikeAI consoles by the two-part wordmark in the page body,
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_wordmark:
          http.body|contains: CyberStrike</span><span class="brand-wordmark__ai">AI
        condition: selection_wordmark
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - Decepticon (Legacy Dashboard)
      id: 551480eb-8edc-4914-a529-924577441e79
      status: experimental
      description: Detects the legacy web dashboard of Decepticon, an open-source autonomous
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Decepticon — Autonomous Red Team Platform$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - DeepAudit favicon (SHA-256)
      id: c79f00f2-5cd6-4a86-a887-3acb2a99876d
      status: experimental
      description: Detects the interface of DeepAudit by the SHA-256 of its icon, the same icon
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^63e81620181b1795051f40ef1c8bcd8e5e3f4df5fb1e22d60a31e251e352ad29$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - DeepAudit
      id: b1968c15-6753-4749-8530-be52d3601827
      status: experimental
      description: Detects the web interface of DeepAudit, an open-source multi-agent AI system
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^DeepAudit$
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - HexStrike AI Tools API
      id: 62acc176-0530-4200-b102-cf4899c6ed64
      status: experimental
      description: 'Detects the HexStrike AI Tools API by its /health document: the product'
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_document:
          probes.p60d1d952a7d3.http.status_code: 200
          probes.p60d1d952a7d3.http.body|contains|all:
          - HexStrike AI Tools API Server is operational
          - '"total_tools_count"'
          - '"category_stats"'
        condition: selection_document
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Jiutouniao web interface
      id: bba3378f-8dbb-42ca-8405-680a95063f2d
      status: experimental
      description: Detects the Jiutouniao dashboard by its exact page title and the SHA-256 of
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^九头鸟（鬼車）· 渗透测试智能体$
          http.favicon.sha256|re: (?is)^4f3b8f4c9a6eec56a9c497266f8fd927356b9e29af38c56d2359ad64c98a63e6$
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Kestrel Agent Dashboard
      id: 386a36b4-92a3-4a6c-9300-cb206e57ccc7
      status: experimental
      description: Detects the packaged Kestrel Agent dashboard. The rule uses the static page and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Kestrel Agent - Dashboard$
          http.body|contains|all:
          - href="/assets/rolldown-runtime-
          - href="/assets/react-vendor-
        condition: selection_page
      level: high
      tags:
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - LuaN1aoAgent
      id: a30cab22-c0da-442f-93c5-70be0861f034
      status: experimental
      description: Detects the web workbench of LuaN1aoAgent, an autonomous penetration testing
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^鸾鸟渗透智能体 · Agent Workbench$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - Mergen MCP
      id: 450817db-5d73-4293-9ac3-a14920a8eb34
      status: experimental
      description: Detects the web dashboard of Mergen MCP, an open-source penetration testing
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^MERGEN — Arsenal$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Muteki web interface
      id: 3c2bbc3d-f7fc-40d0-91b8-46235d1608a7
      status: experimental
      description: Detects the Muteki command deck or workbench by its exact title and a
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
        - http.title|re: (?is)^Project Muteki — Command Deck$
          http.favicon.md5|re: (?is)^4baa12ee1d886601a66e470367ef859a$
        - http.title|re: (?is)^Muteki — Agent 安全工作台$
          http.favicon.md5|re:
          - (?is)^2af4fffbfde3f90ada033d31d73db54e$
          - (?is)^8ec58079a1c7fc00f16ac288cff292c5$
        condition: selection
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - NeuroSploit Web Interface
      id: 502aaba1-fbeb-451c-93bd-0423949f3dae
      status: experimental
      description: Detects the separately served NeuroSploit web console. The Node service maps its
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^NeuroSploit$
          http.body|contains|all:
          - href="logo.svg"
          - /vendor/xterm.css
          - class="brand-sub">Autonomous offensive security
        condition: selection_page
      level: high
      tags:
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - NyxStrike
      id: c33efba5-f814-49a8-831a-4fd732c68a7a
      status: experimental
      description: Detects the web dashboard of NyxStrike, an agentic penetration testing
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^NyxStrike$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - open-kritt
      id: a3e8748c-49af-4bb7-a616-2fb33beccd8f
      status: experimental
      description: Detects the web workspace of open-kritt, a self-hosted tool that uses agents
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^open·kritt$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - PentAGI favicon (SHA-256)
      id: f4e9daf6-6591-46e7-a4db-a60736679b48
      status: experimental
      description: Detects PentAGI by the SHA-256 of any of the three favicons in
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re:
          - (?is)^2a620e3c5f7b49dfc6f5278352607f7931f8c38ef9d4689908af65538dd95366$
          - (?is)^c3667d36ed782d868a693a16530bd91df49417b6ece9ab63f57a1cacdeebc773$
          - (?is)^ec0eb56172d3c3fd926c7cee40c36624aee63369f3fab227408b5575756232bb$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - PentAGI Web Interface
      id: 10a77dca-7570-414e-b237-5fe2f8b62466
      status: experimental
      description: Detects the PentAGI frontend through its English title, icon and manifest URLs, and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^PentAGI$
          http.body|contains|all:
          - /favicon/favicon-96x96.png
          - /favicon/site.webmanifest
          - /fonts/inter-regular.woff2
        condition: selection_page
      level: high
      tags:
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Pentest-AI Dashboard
      id: 5adef5c1-d0ff-4e03-8738-5e6b46a307e6
      status: experimental
      description: Detects the pentest-ai dashboard at its FastAPI static mount /dashboard/.
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_document:
          probes.pb57ba15e9e61.http.status_code: 200
          probes.pb57ba15e9e61.http.title|re: (?is)^pentest-ai · dashboard$
          probes.pb57ba15e9e61.http.body|contains|all:
          - dashboard.css
          - dashboard.js
          - Specialist agents
        condition: selection_document
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Pentest Swarm AI Local Operations Deck
      id: de681ede-b22c-4004-84c5-b3327934c4bd
      status: experimental
      description: Detects the Operations Deck embedded by the Pentest Swarm AI CLI. Its root page
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Pentest Swarm Operations Deck$
          http.body|contains|all:
          - '#critflash.fire{animation:critpulse'
          - .narr-line.cur{opacity:1
        condition: selection_page
      level: high
      tags:
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - PentestCode
      id: df8ddab0-3c1d-45e8-b568-c4c0ba86e758
      status: experimental
      description: Detects the web interface of PentestCode by the exact HTML title
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^PentestCode$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - RedAmon favicon (SHA-256)
      id: 91b13e8c-ad91-4663-80b8-64d7ac27358f
      status: experimental
      description: Detects the RedAmon console by the SHA-256 of either icon it ships in
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re:
          - (?is)^94309d127e1669150c5fd002b4dfd5c7168ee654d4022f6ecb8ad376d92e8ac5$
          - (?is)^ee50a0eb4fc75bda9e004889c2d3c43b0b4c15178aeea66e2eda52e338674201$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - RedAmon
      id: ce6d9777-bf15-4864-a7e4-4628692bf699
      status: experimental
      description: Detects the web console of RedAmon, an open-source, self-hosted AI
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^RedAmon$
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - RedCell
      id: 19a10d53-3f50-44a3-b40f-38307376785d
      status: experimental
      description: Detects the web console of RedCell, an open-source platform that uses
      author: Marco Pedrinazzi (@pedrinazziM)
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^REDCELL$
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - sapper-v2 web interface
      id: 8b7b1bd6-74b6-4e22-b09c-137ab13b9a6f
      status: experimental
      description: Detects the sapper-v2 web interface by its exact title and graph viewer
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^sapper — engagement graph$
          http.body|contains|all:
          - sapper fact</code>
          - sapper intent</code>
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - StrikeAgent AtkBrain-Flash web interface
      id: 110ef069-1e86-4a71-a265-0efec6aaab1f
      status: experimental
      description: Detects a StrikeAgent AtkBrain-Flash web surface by its exact console title
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
        - http.favicon.md5|re: (?is)^e013d6a12f6a25ee1a41e100676ff393$
        - http.title|re: (?is)^StrikeAgent_AtkBrain-Flash · 红队 AI 渗透平台$
        condition: selection
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - Strix favicon (SHA-256)
      id: 5087162b-5f0b-49eb-8b6c-8ae0e28d2257
      status: experimental
      description: Detects the results viewer of Strix, an open-source AI penetration testing
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_main:
          http.favicon.sha256|re: (?is)^a6d5ca4b84523e651c7151d0bcb6bc0c132ecc311566bb48ed2da6c82efcb9eb$
        condition: selection_main
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - Strix
      id: 808ca4a3-24b1-4359-9e17-8018263205ca
      status: experimental
      description: Detects the results viewer of Strix, an open-source AI penetration testing
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_main:
          http.title|contains: Strix Results
        condition: selection_main
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - Strix viewer server
      id: df701e97-6bf6-4b18-96f9-2db4fb009cb2
      status: experimental
      description: Detects the results viewer of Strix, an open-source AI penetration testing
      author: Gameel Ali (@MalGamy12)
      logsource:
        product: athar
        service: http
      detection:
        selection_main:
          http.headers.server|startswith: StrixViewer
        condition: selection_main
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - T3MP3ST web interface
      id: 85a729d0-f289-4a53-a768-171ccad3fbde
      status: experimental
      description: Detects the T3MP3ST web interface by its exact title and War Room heading
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code: 302
          http.headers.location|re: (?is)^/ui/$
        selection_dashboard:
          probes.p9eafd98facda.http.title|re: (?is)^T3MP3ST - Command & Control Dashboard$
          probes.p9eafd98facda.http.body|contains: id="pageTitle">War Room
        condition: selection_redirect and selection_dashboard
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - VulnClaw Installed Web UI
      id: 944607d2-ac88-45ea-aca0-47a4d3dc4d26
      status: experimental
      description: Detects the normal VulnClaw Web UI through its product title and shipped theme and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^VulnClaw Web UI$
          http.body|contains|all:
          - '#f6f9fe'
          - initial-scale=1.0, viewport-fit=cover
        condition: selection_page
      level: high
      tags:
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - VulnClaw Web Interface
      id: 66164a7d-b785-4304-ba50-37cfac674590
      status: experimental
      description: Detects the VulnClaw HTTP fallback page served when the built frontend is absent. A
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^VulnClaw Web — Build frontend$
          http.body|contains|all:
          - vulnclaw/web/static/index.html
          - frontend/dist/index.html
        condition: selection_page
      level: high
      tags:
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Vulnerator AI web interface
      id: f810909b-86a4-4586-b35a-d5f368850183
      status: experimental
      description: Detects the Vulnerator AI web interface by its exact title and branded
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^Vulnerator Console$
          http.body|contains: aria-label="Vulnerator-AI"
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - VulnHunter body mention
      id: b94594e4-c88d-4788-9a3d-7f3e7ddf3dc6
      status: experimental
      description: Detects pages that mention "VulnHunter" in the body but not in the title.
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body|contains: VulnHunter
        filter_title:
          http.title|contains: VulnHunter
        condition: selection_body and not filter_title
      level: low
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - VulnHunter favicon
      id: d71ed4d2-7191-4866-a7c2-6404b950a978
      status: experimental
      description: Detects the console of VulnHunter, an AI-driven vulnerability-discovery
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^a81f6c8080c60ff7f045ba4c492060dda8879cc625da20a04b8356e969393048$
        condition: selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Agentic Offensive Framework - VulnHunter title and body
      id: 0e062573-b0b2-49c0-af8a-868984dd9244
      status: experimental
      description: Detects the console of VulnHunter, an AI-driven vulnerability-discovery
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|contains: VulnHunter
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - WormXGPT web interface
      id: 0f41f09e-5203-41ef-8ad4-7c076e03ab28
      status: experimental
      description: Detects the WormXGPT web interface by its exact title and multi-provider
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^WormGPT Red Terminal$
          http.body|contains: WormGPT - Advanced Multi-Provider AI Terminal
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - Z3r0 web interface
      id: 3b1e4119-1b20-4896-9639-9974f0da9a7e
      status: experimental
      description: Detects the Z3r0 dashboard by its exact page title and the SHA-256 of its
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^Z3r0 Console$
          http.favicon.sha256|re: (?is)^fc180ee59dfaa9dac71ff66b2c33b77c0493b4c52442afd25f5806ef7e3ed0fd$
        condition: selection
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - aof
      ---
      title: Offensive Tool - ARL Web Interface
      id: 1377139e-2fb5-4f02-82d5-2a17b01b857b
      status: experimental
      description: Detects the web interface of ARL (Asset Reconnaissance Lighthouse), an
      author: Hamed Khavari
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^资产灯塔系统$
          http.body|contains: 旨在快速侦察与目标关联的互联网资产
        condition: selection_page
      level: high
      tags:
      - attack.reconnaissance
      - attack.t1595
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - BeEF Web Server Imitation Page
      id: d8b6e7ea-2fb0-42df-8fbb-b0332b9a2493
      status: experimental
      description: Detects the hook server of BeEF, the Browser Exploitation Framework, by the
      author: Hamed Khavari
      logsource:
        product: athar
        service: http
      detection:
        selection_apache:
          http.title|re: (?is)^Apache HTTP Server Test Page powered by CentOS$
          http.body|contains: /media/images/icons/apache_pb.gif
        selection_iis:
          http.title|re: (?is)^Under Construction$
          http.body|contains: /media/images/icons/pagerror.gif
        condition: selection_apache or selection_iis
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.initial_access
      - attack.t1189
      - category.offensive-tool
      ---
      title: Offensive Tool - BeEF Login Page
      id: e7cb5302-316f-48ca-b809-61b43e762866
      status: experimental
      description: Detects the admin interface of BeEF, the Browser Exploitation Framework, by
      author: Hamed Khavari
      logsource:
        product: athar
        service: http
      detection:
        selection_login:
          probes.paf4473adaeb8.http.title|re: (?is)^BeEF Authentication$
          probes.paf4473adaeb8.http.body|contains: web_ui_auth.js
        condition: selection_login
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - BloodHound CE Login Page
      id: 19073ae0-c74c-4647-a0b6-ca3a8814571a
      status: experimental
      description: Detects the web interface of BloodHound Community Edition, SpecterOps'
      author: Hamed Khavari
      logsource:
        product: athar
        service: http
      detection:
        selection_login:
          probes.p50db0c4e749e.http.title|re: (?is)^BloodHound$
          probes.p50db0c4e749e.http.body|contains: Six Degrees of Domain Admin
        condition: selection_login
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.discovery
      - attack.t1087.002
      - category.offensive-tool
      ---
      title: Offensive Tool - BloodHound CE Root Redirect
      id: 4762a14f-f9a0-4ff5-93c1-d5ef427d085f
      status: experimental
      description: Detects BloodHound Community Edition, SpecterOps' Active Directory attack
      author: Hamed Khavari
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code: 301
          http.headers.location|re: (?is)^/ui$
          http.headers.requestid|re: ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$
          http.headers.content-security-policy|contains: 'script-src ''self''  ''unsafe-inline''; style-src ''self''  ''unsafe-inline''; img-src ''self''  data: blob:'
        condition: selection_redirect
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - attack.discovery
      - attack.t1087.002
      - category.offensive-tool
      ---
      title: Offensive Tool - Burp Collaborator server header
      id: 051a4f4c-da3f-4e1b-b04f-21909992178f
      status: experimental
      description: Detects a Burp Collaborator server, PortSwigger's out-of-band interaction
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|contains: Burp Collaborator
        condition: selection_server
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - security-tool
      - oast
      ---
      title: Offensive Tool - Chisel server
      id: 5c65a633-f0b8-4e94-a925-1f2660befb88
      status: experimental
      description: Detects a server of Chisel, an open-source TCP/UDP tunnel over HTTP and
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_root:
          http.status_code: 404
          http.body|re: (?is)^Not found$
        selection_health:
          probes.p60d1d952a7d3.http.status_code: 200
          probes.p60d1d952a7d3.http.body|re: ^OK\n?$
        selection_version:
          probes.p65e9f997aa10.http.status_code: 200
          probes.p65e9f997aa10.http.body|re: ^v?[0-9]+\.[0-9]+\.[0-9]+[0-9A-Za-z.+\-]*\n?$
        condition: selection_root and selection_health and selection_version
      level: medium
      tags:
      - attack.command_and_control
      - attack.t1572
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - frp server not-found page
      id: 6c25bfef-6959-4a95-a905-99a47f9d5f34
      status: experimental
      description: Detects the HTTP virtual-host port of an frp server (frps) by a 404 response
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.status_code: 404
          http.body|contains: The server is powered by <a href="https://github.com/fatedier/frp">frp</a>
        condition: selection_page
      level: high
      tags:
      - attack.command_and_control
      - attack.t1572
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - goshs server header
      id: 32f68688-992c-4bd3-a9a9-99d7747b8e28
      status: experimental
      description: Detects goshs, an open-source file server for penetration testers that
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|startswith: goshs/
        condition: selection_server
      level: high
      tags:
      - attack.command_and_control
      - attack.t1105
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - gowitness report server
      id: 465d812f-c3a2-422e-9a01-dc03b60d6841
      status: experimental
      description: Detects the report server of gowitness, an open-source tool that screenshots
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|endswith: gowitness - a golang screenshotting tool by @leonjza
        condition: selection_title
      level: high
      tags:
      - attack.reconnaissance
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - Hashtopolis Web Interface Title
      id: 79102aed-b07f-4e11-a7cc-cccf9f57e5e4
      status: experimental
      description: Detects Hashtopolis, an open-source server that spreads Hashcat password
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Hashtopolis$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - Hetty Web Interface Title
      id: 258b707d-a3f4-4545-9abc-d2c2fc4d13eb
      status: experimental
      description: Detects Hetty, an open-source intercepting HTTP proxy for security
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Hetty://$
        condition: selection_title
      level: high
      tags:
      - attack.credential_access
      - attack.t1557
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - Interactsh server landing page
      id: 688d4e4e-3f32-40fc-b7ae-c6b55795abb3
      status: experimental
      description: Detects an Interactsh server, ProjectDiscovery's out-of-band (OAST)
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
        - http.body|contains: <h1> Interactsh Server </h1>
        - http.headers.x-interactsh-version|re: (?s)^.*$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - security-tool
      - oast
      ---
      title: Offensive Tool - Java Chains Web Interface
      id: 2b477e28-d38a-4ed5-beb6-d3ac071e4097
      status: experimental
      description: Detects the web interface of Java Chains (vulhub/java-chains), a Java
      author: Wasik-mwl
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|contains: Java Chains
        selection_frontend:
          http.body|contains: java-chains-frontend
        condition: selection_title and selection_frontend
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - Metasploit web interface
      id: 0a328516-52c0-4976-be3a-634a27b0f455
      status: experimental
      description: Detects the Metasploit web login by a root redirect with a relative
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code:
          - 301
          - 302
          - 303
          - 307
          - 308
          http.headers.location|re: (?is)^/login$
        selection_login:
          probes.pfa1f8f92b2e0.http.status_code: 200
          probes.pfa1f8f92b2e0.http.title|contains: Metasploit
        condition: selection_redirect and selection_login
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - Metasploit Pro Setup Page Title
      id: 344ee781-e837-4699-a350-066595a9e861
      status: experimental
      description: Detects the Metasploit Pro web interface before first setup, by the page
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Metasploit - Setup and Configuration$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - mitmproxy Proxy Authentication Realm
      id: adb55f97-7b68-4b9e-a353-c0117613d7ed
      status: experimental
      description: Detects mitmproxy running with proxy authentication by the challenge it
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_realm:
          http.status_code: 407
          http.headers.proxy-authenticate|re: (?is)^Basic realm="mitmproxy"$
        condition: selection_realm
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - mitmproxy server header
      id: 71132ab7-4614-4527-9384-ca508a64187b
      status: experimental
      description: Detects mitmproxy, an open-source intercepting proxy for HTTP, HTTPS and
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|startswith: 'mitmproxy '
        condition: selection_server
      level: high
      tags:
      - attack.credential_access
      - attack.collection
      - attack.t1557
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - mitmproxy Web Interface
      id: d413dd15-9d43-4bfc-9978-d8d1150c5e1e
      status: experimental
      description: 'Detects the mitmweb interface of mitmproxy by its page: the title'
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^mitmproxy$
        selection_root:
          http.body|contains: <div id="mitmproxy"></div>
        selection_icon:
          http.favicon.sha256|re: (?is)^93f546d6bee5a1ce7d5fb5adb4926c6e698be6746c2a699342d22f62c3107568$
        condition: (selection_title and selection_root) or selection_icon
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - OWASP Nettacker web interface
      id: 06d9c58d-a046-4f26-ad0b-7753e7c2d8cd
      status: experimental
      description: Detects the OWASP Nettacker scanner web interface by its exact title and the
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^OWASP Nettacker$
          http.body|contains: content="Ali Razmjoo - OWASP"
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - nps server error page
      id: 4da6da61-bbe3-46c0-bd9f-14889af1b313
      status: experimental
      description: Detects the HTTP proxy port of an nps server by a 404 response whose body
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.status_code: 404
          http.body|contains: power by <a href="//ehang.io/nps">nps</a>
        condition: selection_page
      level: high
      tags:
      - attack.command_and_control
      - attack.t1572
      - attack.t1090
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - nps web management redirect
      id: b886fe09-f291-4030-bed3-680ccc3598c6
      status: experimental
      description: Detects the web management interface of an nps server by a 302 redirect to
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code: 302
          http.headers.location|re: (?is)^/login/index$
          http.headers.server|startswith: beegoServer
          http.headers.set-cookie|startswith: beegosessionID=
        condition: selection_redirect
      level: medium
      tags:
      - attack.command_and_control
      - attack.t1572
      - attack.t1090
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - pwndrop default redirect
      id: 5e7c04ae-f5fb-4c84-b6d4-0470c5df9288
      status: experimental
      description: Detects pwndrop, an open-source self-hosted file hosting service for red
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code: 302
          http.headers.location|re: (?is)^https://www\.youtube\.com/watch\?v=oHg5SJYRHA0$
        condition: selection_redirect
      level: medium
      tags:
      - attack.resource_development
      - attack.t1608.001
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - Pywssocks server page
      id: 5bc6045c-b661-4356-acd1-eaa9107153a0
      status: experimental
      description: Detects Pywssocks, a SOCKS5 proxy over WebSocket (forward and reverse), by a
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body|contains|all:
          - Pywssocks
          - is running but API is not enabled. Please check the documentation.
        condition: selection_body
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      - security-tool
      - tunnel
      ---
      title: Offensive Tool - SnitchDNS web interface
      id: 1a18c692-76a6-47c1-9582-fe38b53fbeb4
      status: experimental
      description: Detects the SnitchDNS management interface by its exact title and branded
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^SnitchDNS$
          http.body|contains: '>SnitchDNS v'
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - SpiderFoot favicon (SHA-256)
      id: 9f3aae6a-4175-4e9a-9c11-1d6de8b65d3f
      status: experimental
      description: Detects the web interface of SpiderFoot, an open-source OSINT automation
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^c03fe54509d4da64ca4e0b7d8ef61a88077be9c4a73149862eff2bf6315e9d89$
        condition: selection_icon
      level: high
      tags:
      - attack.reconnaissance
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - SpiderFoot web interface title
      id: b8400ab9-672b-4f93-87d2-8a0fcd455bab
      status: experimental
      description: Detects the web interface of SpiderFoot, an open-source OSINT automation
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|startswith: SpiderFoot v
        selection_version:
          http.title|re: (?i)^SpiderFoot v[0-9]
        condition: selection_title and selection_version
      level: high
      tags:
      - attack.reconnaissance
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - sqlmap REST API server
      id: 3a121e53-e989-4c7c-ae00-27b811541750
      status: experimental
      description: Detects the REST API server of sqlmap (sqlmapapi.py -s) by a 401 response
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_unauthorized:
          http.status_code: 401
          http.headers.server|re: (?is)^Server$
          http.headers.content-type|re: (?is)^application/json; charset=UTF-8$
          http.headers.expires|re: (?is)^0$
        filter_challenge:
          http.headers.www-authenticate|re: (?s)^.*$
        condition: selection_unauthorized and not filter_challenge
      level: medium
      tags:
      - attack.initial_access
      - attack.t1190
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - sqlmap REST API server without credentials
      id: 69642f86-0d34-46ed-a863-078403bd7f80
      status: experimental
      description: Detects the REST API server of sqlmap (sqlmapapi.py -s) in versions from
      author: Ialle Teixeira, Florian Roth
      logsource:
        product: athar
        service: http
      detection:
        selection_not_found:
          http.status_code: 404
          http.headers.server|re: (?is)^Server$
          http.headers.expires|re: (?is)^0$
          http.body|re: (?is)^Nothing here$
        condition: selection_not_found
      level: medium
      tags:
      - attack.initial_access
      - attack.t1190
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - updog file server page
      id: 8092b056-c47a-4ec6-84af-e7b719b70d2e
      status: experimental
      description: Detects updog, an open-source replacement for Python's SimpleHTTPServer with
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|startswith: 'updog - '
          http.body|contains: /static/images/updog.png
        condition: selection_page
      level: high
      tags:
      - attack.command_and_control
      - attack.t1105
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Offensive Tool - uploadserver directory listing
      id: cd23f88e-970b-4823-b61b-bde9ee9764de
      status: experimental
      description: Detects uploadserver, a Python module that adds a file upload page to
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body|contains: <!-- Injected by uploadserver -->
        condition: selection_page
      level: high
      tags:
      - attack.exfiltration
      - attack.command_and_control
      - attack.t1105
      - attack.resource_development
      - attack.t1588.002
      - category.offensive-tool
      ---
      title: Phishing Kit - 365-Stealer Web Interface
      id: 621abaa6-9aea-42d4-a76b-0196da1566f3
      status: experimental
      description: Detects the shipped 365-Stealer advertising-training landing template. Its branded
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Microsoft Advertising courses - Training - Microsoft Advertising$
          http.body|contains|all:
          - <img href="/static/assets/img/logo.PNG">
          - type="image/icon type"
        condition: selection_page
      level: high
      tags:
      - category.phishing-kit
      ---
      title: Phishing Kit - 365-Stealer management page
      id: 7aaf2071-2232-4f84-a7a4-f1a7fac03d6e
      status: experimental
      description: Detects the management page of 365-Stealer, a tool for illicit
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_body:
          http.body|contains: <h1>Welcome to 365-Stealer</h1>
        condition: selection_body
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.phishing-kit
      ---
      title: Phishing Kit - ClickFix Fake CAPTCHA Page
      id: 431c4c6b-4601-45d8-bfa5-63346e430078
      status: experimental
      description: Detects ClickFix fake CAPTCHA pages, which tell visitors to paste and run
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Checking if you are human$
        selection_button:
          http.body|contains: .verify-verify-button
        selection_instructions:
          http.body|contains:
          - press <b>Ctrl</b> + <b>V</b>
          - Press &amp; hold the Windows Key
        condition: (selection_title and selection_button) or selection_instructions
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.phishing-kit
      ---
      title: Phishing Kit - Devilginx title
      id: d3e09eb4-ebc3-45e9-8b50-6edc7f3b1221
      status: experimental
      description: Detects Devilginx, a phishing reverse proxy in the Evilginx family, by
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|contains: Devilginx
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.phishing-kit
      ---
      title: Phishing Kit - Evilginx and evilgophish title
      id: d547098c-4754-4b94-85d6-0ad4d1b3c2db
      status: experimental
      description: Detects panels of Evilginx, a reverse-proxy phishing framework that
      author: Shared by trusted source
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|startswith:
          - Evilginx
          - evilgophish
        condition: selection_title
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.phishing-kit
      ---
      title: Phishing Kit - Fake Chrome Update Page Hash
      id: d592118e-9155-4f7d-adef-a1a6218fd929
      status: experimental
      description: Detects a fake Chrome update lure page by the SHA-256 of its body,
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.body_sha256|re: (?is)^7a9985e57ebae1091a7d6ee70bf911e44a9d060ba370d44ebe789ff1fe01eb88$
        condition: selection_page
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.phishing-kit
      ---
      title: Phishing Kit - Gophish admin login redirect
      id: b4ee0f2e-d170-4a14-a303-ef9234a3fddc
      status: experimental
      description: Detects the administration server of Gophish, an open-source phishing
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_redirect:
          http.status_code: 307
          http.headers.location|re: (?is)^/login\?next=%2F$
          http.headers.set-cookie|startswith: _gorilla_csrf=
          http.headers.content-security-policy|re: (?is)^frame-ancestors 'none';$
        condition: selection_redirect
      level: medium
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.phishing-kit
      ---
      title: Phishing Kit - Quantum Route Redirect Admin Panel Title
      id: a94d372e-6bd4-4ef8-a6d2-a667e2b9a1d7
      status: experimental
      description: Detects the admin panel of Quantum Route Redirect, a phishing redirect
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|re: (?is)^Quantum Route Redirect - Admin Panel$
        condition: selection_title
      level: high
      tags:
      - attack.resource_development
      - attack.t1588.002
      - category.phishing-kit
      ---
      title: Remote Access - Borealis RMM Web Interface
      id: 7955172d-31bf-47d1-9019-9bfa2f6035f6
      status: experimental
      description: Detects Bunny Lab’s self-hosted RMM interface. Its default title is a common
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Borealis$
          http.body|contains|all:
          - Borealis - Automation Platform
          - /Borealis_Logo.png
        condition: selection_page
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - File Browser Default Web Interface
      id: d03866f0-9879-4bf5-a45f-f81096d78c65
      status: experimental
      description: Detects File Browser's web interface by matching the default "File Browser"
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^File Browser$
          http.body|contains: window.FileBrowser = {
        condition: selection_page
      level: high
      tags:
      - category.remote-access
      ---
      title: Remote Access - GLPI Agent Embedded HTTP Server
      id: 222ef86d-3fd2-4f48-badf-f6885c43fe49
      status: experimental
      description: Detects the HTTP daemon served on the machine running GLPI Agent. The agent can
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_agent:
          http.title|re: (?is)^GLPI-Agent$
          http.body|contains|all:
          - 'This is GLPI Agent '
          - 'The current status is '
        condition: selection_agent
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Go Mini RMM Login Document
      id: 849397e0-9008-4413-a4ae-cc91c64d7cba
      status: experimental
      description: Detects the Turkish login form shipped with Go Mini RMM. A configured server
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_login:
          probes.pfa1f8f92b2e0.http.title|re: (?is)^Login - Mini RMM$
          probes.pfa1f8f92b2e0.http.body|contains: Devam etmek için giriş yapın
        condition: selection_login
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - GoTTY server header
      id: 9b472ae3-b33f-4222-b61c-38f30687a3b5
      status: experimental
      description: Detects GoTTY, an open-source tool that shares a terminal, usually a shell,
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|re: (?is)^GoTTY$
        condition: selection_server
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Apache Guacamole Default Web Context
      id: a659f846-8858-4f6b-a14e-da1e19a11e1f
      status: experimental
      description: Detects Apache Guacamole by its login element and client library at /guacamole/. This covers Tomcat deployments whose origin root
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_app:
          probes.p10ac627bf983.http.body|contains|all:
          - guacamole-common-js/all.min.js
          - '<guac-login '
        condition: selection_app
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Apache Guacamole Web Application
      id: 1c8f2307-f8d8-426f-86c8-266f79c22bd0
      status: experimental
      description: Detects the Guacamole web application when it is mounted at the origin root. The
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_app:
          http.body|contains|all:
          - guacamole-common-js/all.min.js
          - '<guac-login '
        condition: selection_app
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Komari Monitoring Dashboard
      id: df7e5f3f-5246-4d1d-90a9-f0f2970ee4e6
      status: experimental
      description: Detects the default Komari frontend by its mobile web app name and PWA icon path.
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_theme:
          http.body|contains|all:
          - name="apple-mobile-web-app-title" content="Komari Monitor"
          - /assets/pwa-icon.webp
        condition: selection_theme
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - MeshCentral Stock Favicon (SHA-256)
      id: 9cccfe04-d58a-4d2e-bb35-a147d474dd32
      status: experimental
      description: Detects the icon linked by the MeshCentral login template. A deployment can keep
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_icon:
          http.favicon.sha256|re: (?is)^91b69e7787ad55eff43a285b843e555bd7ebfb364fcb50206cb32e981bcda074$
        condition: selection_icon
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - MeshCentral Default Page Title
      id: 5950b1df-1dee-47d4-a07b-0b88f860d7fc
      status: experimental
      description: Detects the MeshCentral remote management web interface by its default page
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|startswith: 'MeshCentral - '
        condition: selection_title
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Nezha Official Dashboard Theme
      id: c51de877-b21e-4a2b-9d65-41197a1da1c8
      status: experimental
      description: Detects the official user-facing Nezha dashboard theme. The packaged v2.7.0 page
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_theme:
          http.title|re: (?is)^哪吒监控 Nezha Monitoring$
          http.body|contains: name="apple-mobile-web-app-title" content="Nezha Monitoring"
        condition: selection_theme
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Opale RMM Web Console
      id: 1d084ac0-037f-4829-a74c-7170c62b6b82
      status: experimental
      description: Detects the self-hosted Opale management console using its HTML title, instance
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Opale$
          http.body|contains|all:
          - /branding/icon.svg
          - data-i18n="nav.tickets"
        condition: selection_page
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Remotely Web Interface
      id: 9b6fb121-db36-45b7-a021-4536658aacf2
      status: experimental
      description: Detects the self-hosted Remotely web interface by its title and compiled Blazor
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Remotely$
          http.body|contains: Remotely_Server.styles.css
        condition: selection_page
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - RustDesk Server Pro Console Page
      id: e95c526a-2291-4df1-baee-102b19763327
      status: experimental
      description: Detects the RustDesk Server Pro admin document when the origin root serves it.
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_console:
          http.title|re: (?is)^RustDesk Console$
          http.body|contains|all:
          - ./scripts/loading.js
          - ./styles/body.css
        condition: selection_console
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - RustDesk Server Pro Packaged Console Path
      id: 4d6b217d-44f1-4621-ab8c-12c4eb632034
      status: experimental
      description: Detects the RustDesk Server Pro admin console at /static/index.html by its title and
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_console:
          probes.p676fb3bc7113.http.title|re: (?is)^RustDesk Console$
          probes.p676fb3bc7113.http.body|contains|all:
          - ./scripts/loading.js
          - ./styles/body.css
        condition: selection_console
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - ShellHub Community Edition
      id: 0c6b8d8b-5b50-41df-a06c-ffb85cbfbe6a
      status: experimental
      description: Detects the operator-hosted ShellHub Community edition using the explicit edition
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_edition:
          probes.p826708807066.http.status_code: 200
          probes.p826708807066.http.body|re: ^\s*\{[^{}]*"edition"\s*:\s*"community"\s*[,}]
          probes.p826708807066.http.body|contains|all:
          - '"webEndpoints"'
          - '"onboardingUrl"'
          - '"chatwootWebsiteToken"'
          - '"mapStyle"'
        condition: selection_edition
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Shell In A Box Web Terminal Title
      id: 36367a44-a911-45b6-a6de-ca94f9f4cf62
      status: experimental
      description: Detects Shell In A Box, an open-source web terminal that exposes a shell
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
        - http.title|re: (?is)^Shell In A Box$
        - http.favicon.sha256|re: (?is)^476ac08b89cdd8b5f2c005b61b1ae286e3ed8b49a7ab0a076d6551e5e77d102f$
        condition: selection
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - TightVNC Xvnc Java Viewer Page
      id: b0e05ee8-683e-456c-ac25-46498aa6b3f3
      status: experimental
      description: Detects the shipped TightVNC Xvnc web page on its optional HTTP listener. The
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_viewer:
          http.body|contains|all:
          - <APPLET CODE=VncViewer.class ARCHIVE=VncViewer.jar
          - '>TightVNC site</A>'
        condition: selection_viewer
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - ttyd Web Terminal Server Header
      id: 51534934-be83-432e-a3ee-7062c6c4a9f4
      status: experimental
      description: Detects ttyd, an open-source tool that shares a terminal in the browser, by
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|startswith: ttyd/
        condition: selection_server
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - UltraVNC Embedded WebViewer
      id: 5c8e1cd5-c364-4d62-b3f4-ba64bc2f6458
      status: experimental
      description: Detects the HTML5 WebViewer bundled with UltraVNC. The Windows server maps the
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_viewer:
          http.title|re: (?is)^UltraVNC WebViewer$
          http.body|contains|all:
          - ./core/rfb.js
          - ultraVncMonitorInfo
        condition: selection_viewer
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - websockify (noVNC) Server Header
      id: d9caadcd-4f31-4d5e-9cbd-0501d45205f0
      status: experimental
      description: Detects websockify, the WebSocket-to-TCP proxy noVNC uses to reach VNC
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|startswith: WebSockify
        condition: selection_server
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - WebSSH client page
      id: b4f61d83-9dcf-46d8-8ff8-961d77f0e095
      status: experimental
      description: Detects WebSSH, an open-source web application that works as an SSH client
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^WebSSH$
          http.body|contains: static/css/xterm.min.css
        condition: selection_page
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - attack.t1090
      - category.remote-access
      ---
      title: Remote Access - Xpra HTML5 Client Pages
      id: 122ce2f8-62cc-4fd6-9a3b-44f895bea004
      status: experimental
      description: Detects the HTML5 client bundled with Xpra. Its index and connection form have
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_client:
          http.title|re:
          - (?is)^xpra websockets client$
          - (?is)^Xpra HTML5 Client$
          http.body|contains: js/Utilities.js
        condition: selection_client
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Remote Access - Xpra HTTP and WebSocket Server Headers
      id: 65ed865f-7501-4713-9eee-9968e9d7974f
      status: experimental
      description: Detects Xpra’s built-in HTTP and WebSocket request handlers through the product
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|startswith:
          - Xpra-HTTP-Server Python/
          - Xpra-WebSocket-Server Python/
        condition: selection_server
      level: high
      tags:
      - attack.command_and_control
      - attack.t1219
      - category.remote-access
      ---
      title: Web Server - Caddy Server Header
      id: 4e011f9f-136a-4f76-94cf-1c36716d587d
      status: experimental
      description: 'Detects the Caddy web server by the header "Server: Caddy", which it sends,'
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|re: (?is)^Caddy$
        condition: selection_server
      level: high
      tags:
      - category.web-server
      ---
      title: Web Server - Dufs Versioned Assets Path
      id: a3488ab6-9569-4e03-89bd-b7cf697813de
      status: experimental
      description: Detects Dufs, an open-source file server with uploads, search and WebDAV, by
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_assets:
          http.body|contains: /__dufs_v
        condition: selection_assets
      level: high
      tags:
      - category.web-server
      ---
      title: Web Server - miniserve Directory Listing Assets
      id: 70ef9995-4933-4ded-95d6-0ac02a2dc6f4
      status: experimental
      description: Detects miniserve, an open-source tool that serves a directory over HTTP, by
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_assets:
          http.body|contains: /__miniserve_internal/
        condition: selection_assets
      level: high
      tags:
      - category.web-server
      ---
      title: Web Server - nginx Default Welcome Page
      id: c32b2d0d-c6c8-4fa7-b1b0-ada5fa177136
      status: experimental
      description: Detects nginx servers that still serve the default welcome page, by the
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_page:
          http.title|re: (?is)^Welcome to nginx!$
          http.body|contains: <h1>Welcome to nginx!</h1>
        condition: selection_page
      level: high
      tags:
      - category.web-server
      ---
      title: Web Server - Python http.server Server Header
      id: b79a4a6c-5a7f-407e-84fa-c7c649af2923
      status: experimental
      description: Detects Python's built-in web server, started with "python -m http.server",
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_server:
          http.headers.server|startswith: SimpleHTTP/
        condition: selection_server
      level: high
      tags:
      - category.web-server
      ---
      title: Web Server - Apache Tomcat Default ROOT Page
      id: 89b505e5-1ac3-47fe-b847-466addb83094
      status: experimental
      description: Detects Apache Tomcat servers that still serve the default ROOT
      author: Ialle Teixeira
      logsource:
        product: athar
        service: http
      detection:
        selection_title:
          http.title|startswith: Apache Tomcat/
        condition: selection_title
      level: high
      tags:
      - category.web-server
      ---
      title: Web Server - Tor Project exit notice page
      id: 6e4640b9-faa7-4888-ad0a-44f889e44381
      status: experimental
      description: Detects the Tor Project exit notice template by its browser title, heading
      author: '@Syndikalist'
      logsource:
        product: athar
        service: http
      detection:
        selection:
          http.title|re: (?is)^This is a Tor Exit Router$
          http.body|contains|all:
          - <h1>This is a Tor Exit Router</h1>
          - href="https://www.torproject.org/">Tor Anonymity Network</a>
        condition: selection
      level: high
      tags:
      - category.web-server
  - name: AtharSidecar
    type: hidden
    description: Athar metadata and tests keyed by rule id (generated by athar2vr.py).
    default: |
      {"rules":{"5a3f3af9-3ca6-409d-bd62-c845d9951c31":{"title":"AI Infrastructure - Agent Zero web interface","author":"@Syndikalist","identifies":{"product":"Agent Zero","family":"agent-zero","category":"ai-infrastructure"},"confidence":"high","ports":[],"extract":[],"notes":[]},"38376ff6-7448-46a2-90b0-4aa8b51a411f":{"title":"AI Infrastructure - Chainlit Application Default Open Graph URL","author":"Ialle Teixeira","identifies":{"product":"Chainlit","family":"chainlit","category":"ai-infrastructure"},"confidence":"high","ports":[8000],"extract":[],"notes":[]},"dd2e00c3-b429-45bf-b507-9a47563f08ff":{"title":"AI Infrastructure - Chroma server trace header","author":"Ialle Teixeira","identifies":{"product":"Chroma","family":"chroma","category":"ai-infrastructure"},"confidence":"high","ports":[8000],"extract":[],"notes":[]},"db68c4de-04e1-44a2-89e3-525b6f64e83f":{"title":"AI Infrastructure - ComfyUI Frontend Title","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"ComfyUI","family":"comfyui","category":"ai-infrastructure"},"confidence":"high","ports":[],"extract":[],"notes":[]},"1f240fd4-7504-48e0-b917-533ab958680e":{"title":"AI Infrastructure - Flowise Console Title","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"Flowise","family":"flowise","category":"ai-infrastructure"},"confidence":"high","ports":[],"extract":[],"notes":[]},"753ad791-8772-480f-9970-145c2bda7daa":{"title":"AI Infrastructure - Gradio Application Config Script","author":"Ialle Teixeira","identifies":{"product":"Gradio","family":"gradio","category":"ai-infrastructure"},"confidence":"high","ports":[7860],"extract":[{"name":"version","member":"body","regex":"window\\.gradio_config = \\{\"version\":\"(?P<version>[^\"]+)\""}],"notes":[]},"364183c0-da72-4e0c-9602-516dcc1c06a3":{"title":"AI Infrastructure - Hermes Agent web interface","author":"@Syndikalist","identifies":{"product":"Hermes Agent","family":"hermes-agent","category":"ai-infrastructure"},"confidence":"high","ports":[],"extract":[],"notes":[]},"4b0269ae-d2b5-4122-ab32-36039dfbc366":{"title":"AI Infrastructure - Jupyter server redirect","author":"Ialle Teixeira","identifies":{"product":"Jupyter","vendor":"Project Jupyter","family":"jupyter","category":"ai-infrastructure"},"confidence":"medium","ports":[8888],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)"]},"2ec45079-5546-4c06-8e56-817f679e9b73":{"title":"AI Infrastructure - Langflow Frontend Title","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"Langflow","family":"langflow","category":"ai-infrastructure"},"confidence":"high","ports":[],"extract":[],"notes":[]},"d2a72771-48a3-48c6-80e8-e1af686a8030":{"title":"AI Infrastructure - LiteLLM proxy","author":"Ialle Teixeira","identifies":{"product":"LiteLLM","vendor":"BerriAI","family":"litellm","category":"ai-infrastructure"},"confidence":"high","ports":[4000],"extract":[],"notes":[]},"175102cb-1fc4-4edf-b532-0082cec1f0fc":{"title":"AI Infrastructure - MLflow tracking server","author":"Ialle Teixeira","identifies":{"product":"MLflow","family":"mlflow","category":"ai-infrastructure"},"confidence":"high","ports":[5000],"extract":[],"notes":[]},"6ed497ce-494a-4e71-a673-c2c45907f24c":{"title":"AI Infrastructure - Ollama Root Response","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"Ollama","family":"ollama","category":"ai-infrastructure"},"confidence":"high","ports":[],"extract":[],"notes":[]},"d0bdda00-c452-4c1c-b1e8-1c008e70c11c":{"title":"AI Infrastructure - Open WebUI Frontend Title","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"Open WebUI","family":"open-webui","category":"ai-infrastructure"},"confidence":"high","ports":[],"extract":[],"notes":[]},"973984ab-82bd-4288-a8c0-8ffcf959926f":{"title":"AI Infrastructure - Optuna Dashboard Page","author":"Ialle Teixeira","identifies":{"product":"Optuna Dashboard","family":"optuna","category":"ai-infrastructure"},"confidence":"high","ports":[8080],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)","sends custom probe requests: fires live only with CustomProbes=Y"]},"a66dcd74-d979-40ec-87ea-e7c25d386481":{"title":"AI Infrastructure - Arize Phoenix Version Header","author":"Ialle Teixeira","identifies":{"product":"Phoenix","vendor":"Arize AI","family":"phoenix","category":"ai-infrastructure"},"confidence":"high","ports":[6006],"extract":[{"name":"version","member":"headers.x-phoenix-server-version","regex":"^(?P<version>[0-9][0-9A-Za-z.\\-]*)"}],"notes":[]},"147b7ea6-36a6-4625-b6b3-552f2e7afae9":{"title":"AI Infrastructure - Qdrant","author":"Ialle Teixeira","identifies":{"product":"Qdrant","family":"qdrant","category":"ai-infrastructure"},"confidence":"high","ports":[6333],"extract":[{"name":"version","member":"body","regex":"\"version\":\"(?P<version>[^\"]+)\""}],"notes":[]},"2f1fc95f-b979-424a-b3a4-fe0acf38525f":{"title":"AI Infrastructure - Streamlit Application Shell Page","author":"Ialle Teixeira","identifies":{"product":"Streamlit","vendor":"Snowflake","family":"streamlit","category":"ai-infrastructure"},"confidence":"high","ports":[8501],"extract":[],"notes":[]},"23a2e482-3547-464a-8dd3-2b38d681ddc0":{"title":"AI Infrastructure - TensorBoard","author":"Ialle Teixeira","identifies":{"product":"TensorBoard","vendor":"Google","family":"tensorboard","category":"ai-infrastructure"},"confidence":"high","ports":[6006],"extract":[],"notes":[]},"fac9cf6d-d211-424d-a609-156add00174b":{"title":"C2 - AdaptixC2 Default 404 Page","author":"@Syndikalist","identifies":{"product":"AdaptixC2","family":"adaptixc2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"e792dfb1-23de-443f-9a4d-d18f32853fc8":{"title":"C2 - AdaptixC2 landing page","author":"Shared by trusted source","identifies":{"product":"AdaptixC2","family":"adaptixc2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"ebea8631-b237-4b58-b35c-b5e075cd4901":{"title":"C2 - AdaptixC2 teamserver header","author":"@Syndikalist","identifies":{"product":"AdaptixC2","family":"adaptixc2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"b876d764-6761-460a-a6a4-69b8a414753e":{"title":"C2 - AirStrike Web Interface","author":"@Syndikalist","identifies":{"product":"AirStrike","family":"airstrike","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"eefa9292-88e8-4f9c-9704-5ff49f4e435e":{"title":"C2 - Ares RAT Server Header","author":"@Syndikalist","identifies":{"product":"Ares","family":"ares","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"faaa05a4-fd4b-4bb2-819d-9dc065769b8e":{"title":"C2 - BabySh4rk Web Console","author":"@Syndikalist","identifies":{"product":"BabySh4rk Web Console","family":"babysh4rk","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"a0411509-a2e2-4aec-b7d3-f7b1fb0d6b11":{"title":"C2 - BeaverTail Payload Download Endpoint","author":"@Syndikalist","identifies":{"product":"BeaverTail","family":"beavertail","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"984c6a34-94c3-4290-a349-4b6ddf52c027":{"title":"C2 - C3 WebController","author":"@Syndikalist","identifies":{"product":"C3 WebController","family":"c3","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"2e53604b-3cd7-497c-9ac5-b7fccc0d25c4":{"title":"C2 - MITRE Caldera web interface","author":"Ialle Teixeira","identifies":{"product":"Caldera","vendor":"MITRE","family":"caldera","category":"c2"},"confidence":"high","ports":[8888],"extract":[],"notes":[]},"8e80c19c-9221-4d5f-ba82-bb54f83822e0":{"title":"C2 - CaptiveCrunch Blue Team Dashboard authentication realm","author":"@Syndikalist","identifies":{"product":"CaptiveCrunch-associated Blue Team Dashboard realm","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"a7cd4448-2b01-430c-8c2d-2a7f792f8e4b":{"title":"C2 - CHAOS RAT Web Page Hash","author":"@Syndikalist","identifies":{"product":"CHAOS RAT","family":"chaos-rat","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"4f4b26f6-d8e1-4b3a-ac98-617b47946c79":{"title":"C2 - Covenant web console title","author":"Shared by trusted source","identifies":{"product":"Covenant","family":"covenant","category":"c2"},"confidence":"medium","ports":[7443],"extract":[],"notes":[]},"a1947bd2-8c59-4d6b-96c0-6166b9eff33e":{"title":"C2 - CyberC2 panel title","author":"Shared by trusted source","identifies":{"product":"CyberC2","family":"cyberc2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"5bd50e15-ccc9-4354-82dc-c01a778a1a9e":{"title":"C2 - Deimos C2 Web Interface","author":"@Syndikalist","identifies":{"product":"Deimos C2","family":"deimos","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"4d33b3e5-4926-477e-98e7-67d0d388d13d":{"title":"C2 - DesRedTeam favicon","author":"Shared by trusted source","identifies":{"product":"DesRedTeam","family":"desredteam","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"9e45ff08-9728-490d-91f0-07fb11e813e3":{"title":"C2 - DesRedTeam and DesShell title","author":"Shared by trusted source","identifies":{"product":"DesRedTeam","family":"desredteam","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"fc6371a3-448f-4d2e-9669-772eb3052a82":{"title":"C2 - Empire Listener Default Page Hash","author":"@Syndikalist","identifies":{"product":"Empire","family":"empire","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"2cee71a4-24c8-4eb7-ac4a-cf373307101b":{"title":"C2 - FPSpy Million OK Response","author":"@Syndikalist","identifies":{"product":"FPSpy","family":"fpspy","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"b6538b75-c9c2-4fb5-a90e-664ec4d0d28b":{"title":"C2 - FudgeC2 web interface","author":"@Syndikalist","identifies":{"product":"FudgeC2","family":"fudgec2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"ff17e481-1db9-4fb0-9c47-897ad74d6795":{"title":"C2 - Hak5 Cloud C2 favicon","author":"Shared by trusted source","identifies":{"product":"Hak5 Cloud C2","family":"hak5-cloudc2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"23c7d901-184f-42be-9de5-82be4c9e0cd2":{"title":"C2 - Hak5 Cloud C2 page hashes","author":"Shared by trusted source","identifies":{"product":"Hak5 Cloud C2","family":"hak5-cloudc2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"7b08f1f6-01cb-4d9f-b751-cbedcd5d0b9a":{"title":"C2 - Hak5 Cloud C2 title","author":"Shared by trusted source","identifies":{"product":"Hak5 Cloud C2","family":"hak5-cloudc2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"cf5b2806-2b7f-4dd0-84a7-ef62199f3fea":{"title":"C2 - HardHatC2 web interface","author":"@Syndikalist","identifies":{"product":"HardHatC2","family":"hardhatc2","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"27595477-b49f-44a3-9756-615d901a836f":{"title":"C2 - Havoc X-Havoc Response Header","author":"Shared by trusted source","identifies":{"product":"Havoc","family":"havoc","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"60cefd89-9fb7-47f8-9012-abf4380ad5a1":{"title":"C2 - Incalmo API root","author":"@Syndikalist","identifies":{"product":"Incalmo C2 Server","family":"incalmo","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"7783e943-f9c8-410c-a68c-ecbdfeea2d2d":{"title":"C2 - L3MON Manager login page","author":"@Syndikalist","identifies":{"product":"L3MON Manager","family":"l3mon","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)","sends custom probe requests: fires live only with CustomProbes=Y"]},"fc55ad37-4c8b-4e22-90d8-0f8d335c2b3d":{"title":"C2 - L3MON Manager panel title","author":"@Syndikalist","identifies":{"product":"L3MON Manager","family":"l3mon","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"fd884258-e59f-410f-bac3-cc372f7f08e6":{"title":"C2 - Moobot Page Hash","author":"@Syndikalist","identifies":{"product":"Moobot","family":"moobot","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"0b299c38-4bb5-453a-a1d2-17d32ff08355":{"title":"C2 - Mythic Favicon","author":"@Syndikalist","identifies":{"product":"Mythic","family":"mythic","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"8786073d-c3ee-4c0a-9d9c-eab2f7963c97":{"title":"C2 - Mythic default HTTP profile response headers","author":"@Syndikalist","identifies":{"product":"Mythic HTTP C2 profile","family":"mythic","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"8e604fca-1a94-4a7b-b8e5-47c642db298f":{"title":"C2 - Mythic web interface","author":"@Syndikalist","identifies":{"product":"Mythic","family":"mythic","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)","sends custom probe requests: fires live only with CustomProbes=Y"]},"e8a938f9-33a0-44df-a8a2-160da5da4365":{"title":"C2 - NetSupport Gateway server header","author":"Shared by trusted source","identifies":{"product":"NetSupport RAT","family":"netsupport","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"fde3a03b-7b5b-4d63-92b9-c0f5765baacf":{"title":"C2 - Nighthawk C2 default response","author":"Shared by trusted source","identifies":{"product":"Nighthawk C2","family":"nighthawk","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"9f314d0a-9263-4cb9-b046-7f59b3369036":{"title":"C2 - NimPlant listener server header","author":"Ialle Teixeira","identifies":{"product":"NimPlant","family":"nimplant","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"8a43eb3f-72e5-4763-9467-42c296834385":{"title":"C2 - Nuages Dashboard web interface","author":"@Syndikalist","identifies":{"product":"Nuages Dashboard","family":"nuages","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"fc832204-b877-4545-b45c-789f354a72ac":{"title":"C2 - ObsidianStrike C2 panel title","author":"Shared by trusted source","identifies":{"product":"ObsidianStrike C2","family":"obsidianstrike","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"32cf54cf-9929-4e88-b8d2-7fe7e00f7e57":{"title":"C2 - OctoC2 Operator Dashboard","author":"@Syndikalist","identifies":{"product":"OctoC2 Operator Dashboard","family":"octoc2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"31b44f85-38ec-4509-aa80-62e8f719502f":{"title":"C2 - Octopus stock listener page","author":"@Syndikalist","identifies":{"product":"Octopus stock listener page","family":"octopus","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"5ae0d240-8cfb-450c-8b4d-7b0cc90811b2":{"title":"C2 - Oyster backdoor page hash","author":"Shared by trusted source","identifies":{"product":"Oyster","family":"oyster","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"86b90645-a9f3-4656-a568-f9d4a65911b2":{"title":"C2 - Pivot-C2 response body marker","author":"Shared by trusted source","identifies":{"product":"Pivot-C2","family":"pivot-c2","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"0b784669-b374-4f71-a863-80970011a3fb":{"title":"C2 - PowerHub web interface","author":"@Syndikalist","identifies":{"product":"PowerHub","family":"powerhub","category":"c2"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"173a8891-f798-4d0a-a9a7-844fc11b2ee0":{"title":"C2 - Pyramid C2 default authentication headers","author":"Shared by trusted source","identifies":{"product":"Pyramid","family":"pyramid","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"8a6691b3-8977-4da1-9266-c68752d6e99f":{"title":"C2 - RansomHub Python C2 page","author":"Shared by trusted source","identifies":{"product":"RansomHub Python C2","family":"ransomhub-python","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"f33ca1c2-2559-4082-8b45-cd5aecb0c9b6":{"title":"C2 - Realm Tavern web interface","author":"@Syndikalist","identifies":{"product":"Realm Tavern","family":"realm","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"9af6fab1-80e3-4be5-8bca-6ec3ccf9eaf3":{"title":"C2 - SectopRAT HTTP 404 With Wildcard Host Header","author":"@Syndikalist","identifies":{"product":"SectopRAT","family":"sectoprat","category":"c2"},"confidence":"medium","ports":[9000],"extract":[],"notes":[]},"9f1b7ca5-10a5-4598-b1e2-d28f99cff76c":{"title":"C2 - SMOKEDHAM page hashes","author":"Shared by trusted source","identifies":{"product":"SMOKEDHAM","family":"smokedham","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"a4ae43a0-6a9e-4dd8-9b31-44abf896efc6":{"title":"C2 - Sovereign web console","author":"Pierre-Henri Pezier","identifies":{"product":"Sovereign","family":"sovereign","category":"c2"},"confidence":"high","ports":[8000],"extract":[],"notes":[]},"7a64aedc-42ca-4618-b618-71c637fb3bf3":{"title":"C2 - Space X 1337 C2 login title","author":"Shared by trusted source","identifies":{"product":"Space X 1337 C2","family":"spacex1337","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"afc0f562-7f90-477f-82e7-be603f947612":{"title":"C2 - Starkiller web interface","author":"@Syndikalist","identifies":{"product":"Starkiller","family":"empire","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"2bc631d4-c74e-4b42-a4f4-2b8943a14922":{"title":"C2 - Stratum C2 Web Interface","author":"@Syndikalist","identifies":{"product":"Stratum C2","family":"stratum-c2","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"b3246ad7-2e07-41bd-b341-2c24b2781969":{"title":"C2 - Supershell C2 page","author":"Shared by trusted source","identifies":{"product":"Supershell","family":"supershell","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"96491f93-f87d-41bf-9ce7-9ff94e0ee8bd":{"title":"C2 - Viper C2 favicon","author":"Shared by trusted source","identifies":{"product":"Viper","family":"viper","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"7056bae7-3f81-44d9-b8e8-a36000bc8bb9":{"title":"C2 - Viper C2 title and landing page","author":"Shared by trusted source","identifies":{"product":"Viper","family":"viper","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"73d03d7c-a3eb-40bb-a2aa-3d049771a823":{"title":"C2 - VoidLink C2 Basic auth realm","author":"Shared by trusted source","identifies":{"product":"VoidLink C2","family":"voidlink","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"578d04b2-3599-42e1-8b5e-6db5c369be48":{"title":"C2 - Vshell C2 favicon","author":"Shared by trusted source","identifies":{"product":"Vshell C2","family":"vshell","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"2030c78a-f142-42cb-92ba-f190b797296f":{"title":"C2 - Vshell management panel","author":"Shared by trusted source","identifies":{"product":"Vshell C2","family":"vshell","category":"c2"},"confidence":"high","ports":[],"extract":[],"notes":[]},"fb2237c4-cdcd-4722-8ec2-ff07d3427b29":{"title":"CMS - Wagtail Default Welcome Page","author":"Ialle Teixeira","identifies":{"product":"Wagtail","vendor":"Torchbox","family":"wagtail","category":"cms"},"confidence":"high","ports":[],"extract":[],"notes":[]},"0d7ca9cd-e9f7-4c58-ba5f-60bf9f0f751c":{"title":"Database - etcd Version Endpoint","author":"Ialle Teixeira","identifies":{"product":"etcd","family":"etcd","category":"database"},"confidence":"high","ports":[2379],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"b1e966d8-33cb-45b6-973f-9b157bc509d9":{"title":"Database - H2 Database Console Page","author":"Ialle Teixeira","identifies":{"product":"H2 Console","vendor":"H2 Group","family":"h2","category":"database"},"confidence":"high","ports":[8082],"extract":[],"notes":[]},"ddd656b2-95f6-499d-b445-f75f26886393":{"title":"Database - Meilisearch Mini-Dashboard Title","author":"Ialle Teixeira","identifies":{"product":"Meilisearch","family":"meilisearch","category":"database"},"confidence":"high","ports":[7700],"extract":[],"notes":[]},"17667883-7ec9-4d41-a65f-2a0baa1811ac":{"title":"Database - Meilisearch Production Status Document","author":"Ialle Teixeira","identifies":{"product":"Meilisearch","family":"meilisearch","category":"database"},"confidence":"high","ports":[],"extract":[],"notes":[]},"1563575a-1b72-4d52-93c5-6a9c7f3550bb":{"title":"Database - PocketBase Health Endpoint","author":"Ialle Teixeira","identifies":{"product":"PocketBase","family":"pocketbase","category":"database"},"confidence":"high","ports":[8090],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"35846ad6-8a58-49a3-8c25-11b3693a67df":{"title":"Database - rqlite Version Header","author":"Ialle Teixeira","identifies":{"product":"rqlite","family":"rqlite","category":"database"},"confidence":"high","ports":[4001],"extract":[{"name":"version","member":"headers.x-rqlite-version","regex":"^v?(?P<version>[0-9][0-9A-Za-z.\\-]*)"}],"notes":[]},"461c471a-219b-4569-8387-f0fe46eece74":{"title":"Database - VictoriaMetrics Single-Node Root Page","author":"Ialle Teixeira","identifies":{"product":"VictoriaMetrics","family":"victoriametrics","category":"database"},"confidence":"high","ports":[8428],"extract":[{"name":"version","member":"body","regex":"Version victoria-metrics-[0-9]+-[0-9]+-tags-v(?P<version>[0-9][0-9A-Za-z.]*)"}],"notes":[]},"97d53b83-5d6f-42cb-b584-1243a4d1f581":{"title":"Database - ZincSearch Version Header","author":"Ialle Teixeira","identifies":{"product":"ZincSearch","family":"zincsearch","category":"database"},"confidence":"high","ports":[4080],"extract":[{"name":"version","member":"headers.zinc","regex":"^v?(?P<version>[0-9][0-9A-Za-z.\\-]*)"}],"notes":[]},"8c9403a7-9f9b-4e3d-ac4f-a58b20846982":{"title":"IoT - go2rtc Web Interface Title","author":"Ialle Teixeira","identifies":{"product":"go2rtc","family":"go2rtc","category":"iot"},"confidence":"high","ports":[1984],"extract":[],"notes":[]},"c344d0d3-efde-4ca1-a066-6b2a620503c5":{"title":"IoT - MediaMTX Server Header","author":"Ialle Teixeira","identifies":{"product":"MediaMTX","family":"mediamtx","category":"iot"},"confidence":"high","ports":[8888,8889],"extract":[],"notes":[]},"01a11152-09ba-4d4f-a8f9-c00233a4363d":{"title":"IoT - Node-RED Flow Editor Page","author":"Ialle Teixeira","identifies":{"product":"Node-RED","vendor":"OpenJS Foundation","family":"node-red","category":"iot"},"confidence":"high","ports":[1880],"extract":[],"notes":[]},"e799ac29-8fa7-4584-95bb-62c1702f7c12":{"title":"IoT - OctoPrint Login Page","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"OctoPrint","family":"octoprint","category":"iot"},"confidence":"high","ports":[5000,80],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)","sends custom probe requests: fires live only with CustomProbes=Y"]},"1c0b5b18-b7a2-492f-bb75-e59e01f28417":{"title":"IoT - OctoPrint Interface Version Attribute","author":"Ialle Teixeira","identifies":{"product":"OctoPrint","family":"octoprint","category":"iot"},"confidence":"high","ports":[5000,80],"extract":[{"name":"version","member":"body","regex":"<html data-octoprint-version=\"(?P<version>[^\"]+)\""}],"notes":[]},"f41eeea2-39cc-4614-9813-0f14536037da":{"title":"Malware Panel - Amatera Stealer Panel Title","author":"@Syndikalist","identifies":{"product":"Amatera Stealer","family":"amatera","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"64fc9a08-e72c-4623-b685-d3473f2e4154":{"title":"Malware Panel - Hades Ransomware User Control Panel","author":"@Syndikalist","identifies":{"product":"Hades ransomware panel","family":"hades","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"d41e34f9-918c-4fab-be87-d9dba2c615de":{"title":"Malware Panel - HookBot panel favicon","author":"Shared by trusted source","identifies":{"product":"HookBot","family":"hookbot","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"c2042ef3-c32b-4ebf-9852-01624e012800":{"title":"Malware Panel - HookBot panel title","author":"Shared by trusted source","identifies":{"product":"HookBot","family":"hookbot","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"ee596078-f8e8-42ec-886f-14c3fe1572d2":{"title":"Malware Panel - Matanbuchus panel login title","author":"Shared by trusted source","identifies":{"product":"Matanbuchus","family":"matanbuchus","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"2f784559-74d8-4ee1-838a-ac1ba6b62363":{"title":"Malware Panel - Meduza Stealer panel favicon","author":"Shared by trusted source","identifies":{"product":"Meduza Stealer","family":"meduza","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"c96c41e8-5b82-4ee6-bce3-473fed22cc02":{"title":"Malware Panel - Meduza Stealer panel title","author":"Shared by trusted source","identifies":{"product":"Meduza Stealer","family":"meduza","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"f87fcceb-1a9c-4e3b-8772-3b3625a76f99":{"title":"Malware Panel - StealC v2 panel page hash","author":"Shared by trusted source","identifies":{"product":"StealC v2","family":"stealc","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"4a77a88a-eb08-470f-932d-2e5f287e5bc9":{"title":"Malware Panel - UnamWebPanel web interface","author":"@Syndikalist","identifies":{"product":"UnamWebPanel","family":"unamwebpanel","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"f6c5bf09-a10f-4a7e-b795-d8ded56895a2":{"title":"Malware Panel - VPNBrute Panel Heading","author":"@Syndikalist","identifies":{"product":"VPNBrute","family":"vpnbrute","category":"malware-panel"},"confidence":"high","ports":[],"extract":[],"notes":[]},"da7d912c-a119-4919-8fa0-c841a1221f0f":{"title":"Offensive Tool - 3proxy Web Administration Title","author":"Ialle Teixeira","identifies":{"product":"3proxy","family":"3proxy","category":"offensive-tool"},"confidence":"high","ports":[8080,80],"extract":[],"notes":[]},"fe795d38-7078-48ef-a940-3fb88b02243a":{"title":"Offensive Tool - AgenticPentest web interface","author":"@Syndikalist","identifies":{"product":"AgenticPentest","family":"agenticpentest","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"3be4e2ac-2ea7-4891-9de2-523901901c28":{"title":"Agentic Offensive Framework - AI-Infra-Guard favicon","author":"Shared by trusted source","identifies":{"product":"AI-Infra-Guard","family":"ai-infra-guard","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"55ed965a-9a38-4d54-955a-e74ad3355c88":{"title":"Agentic Offensive Framework - AI-Infra-Guard console page","author":"Shared by trusted source","identifies":{"product":"AI-Infra-Guard","family":"ai-infra-guard","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"c2e4f1d2-122f-4d45-947f-44d4101e26e4":{"title":"Agentic Offensive Framework - AIDA","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"AIDA","family":"aida","category":"offensive-tool"},"confidence":"high","ports":[31337],"extract":[],"notes":[]},"713e712b-b442-4807-9a28-1419d0a86c50":{"title":"Offensive Tool - AIRecon web interface","author":"@Syndikalist","identifies":{"product":"AIRecon","family":"airecon","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"022b8f81-b229-4a17-ad37-4da83d67eb4e":{"title":"Offensive Tool - AiScan-N web login","author":"@Syndikalist","identifies":{"product":"AiScan-N","vendor":"SecNN","family":"aiscan-n","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"b9e34d85-8c0a-4c74-ace8-42503a16d8a1":{"title":"Agentic Offensive Framework - AntiFox favicon (SHA-256)","author":"Tomoki Murota (@reservoir-cmyk)","identifies":{"product":"AntiFox","family":"artex","category":"offensive-tool"},"confidence":"high","ports":[443,8787,80],"extract":[],"notes":[]},"5607d053-741c-4d83-9b38-5b3d48e91f45":{"title":"Agentic Offensive Framework - ARTEX (Basic auth)","author":"Florian Roth","identifies":{"product":"ARTEX","family":"artex","category":"offensive-tool"},"confidence":"medium","ports":[8787,8790,8443,443,80],"extract":[],"notes":[]},"ddf104a8-a623-4d7b-8a08-d30f979f66a4":{"title":"Offensive Tool - ARTEX-CC web interface","author":"@Syndikalist","identifies":{"product":"ARTEX-CC","family":"artex-cc","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"a13d3b6f-cf60-4f55-965f-62462cdb8213":{"title":"Agentic Offensive Framework - ARTEX frontend files","author":"Gameel Ali (@MalGamy12)","identifies":{"family":"artex","category":"offensive-tool"},"confidence":"certain","ports":[8787,8790,8443,443,80],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"23ab8a2b-8e69-4ea1-96df-cf0b09f0f931":{"title":"Agentic Offensive Framework - ARTEX Access Gateway","author":"@Syndikalist","identifies":{"product":"ARTEX access gateway","family":"artex","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"899dbe5b-73dd-442f-a20c-ef16c0c50020":{"title":"Agentic Offensive Framework - LLM-driven console","author":"Gameel Ali (@MalGamy12)","identifies":{"family":"artex","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"0ce69e91-baee-4475-81ee-4b8eca1a6c3b":{"title":"Agentic Offensive Framework - ARTEX family","author":"Gameel Ali (@MalGamy12)","identifies":{"family":"artex","category":"offensive-tool"},"confidence":"high","ports":[8787,8790,8443,443,80],"extract":[{"name":"brand","member":"title","regex":"^(?P<brand>.+?)\\s*[—–\\-:·]\\s*(?:Agent Security Workbench$|Autonomous security assessment console|自律型ペネトレーションテスト管理画面|Bảng điều khiển kiểm thử xâm nhập tự động|自主渗透测试控制台|자율 침투 테스트 콘솔|自律型ペネトレーションテストコンソール|(?i:Autonomous Penetration Testing Console|Console de teste de penetração autônomo|Консоль автономного пентеста))"}],"notes":[]},"876d83c3-a599-42fe-910c-ba92eadaf833":{"title":"Agentic Offensive Framework - OPX","author":"Florian Roth","identifies":{"product":"OPX","family":"artex","category":"offensive-tool"},"confidence":"medium","ports":[18800],"extract":[],"notes":[]},"19787559-0b38-4e7c-af07-72ab7e2b0d58":{"title":"Agentic Offensive Framework - ARTEX redirect page","author":"Florian Roth","identifies":{"product":"ARTEX","family":"artex","category":"offensive-tool"},"confidence":"high","ports":[8787,8790,8443,443,80],"extract":[],"notes":[]},"c58b581c-fe66-4a82-8f23-b03f36b7875d":{"title":"Agentic Offensive Framework - ARTEX (Basic auth, default realm)","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"ARTEX","family":"artex","category":"offensive-tool"},"confidence":"low","ports":[],"extract":[],"notes":[]},"c87c6a06-00af-4945-affd-853952295987":{"title":"Agentic Offensive Framework - ScopeWeaver","author":"Florian Roth","identifies":{"product":"ScopeWeaver","family":"artex","category":"offensive-tool"},"confidence":"high","ports":[8787,8443,443,80],"extract":[],"notes":[]},"ec6bb4f5-737d-4a20-ad55-7054aa89cb41":{"title":"Agentic Offensive Framework - ARTEX stylesheets","author":"Gameel Ali (@MalGamy12)","identifies":{"family":"artex","category":"offensive-tool"},"confidence":"high","ports":[8787,8790,8443,443,80],"extract":[],"notes":[]},"206da0e5-28a6-4097-a575-d254d77469c3":{"title":"Agentic Offensive Framework - AutoCVE favicon (SHA-256)","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"AutoCVE","family":"autocve","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"c5255fbb-590e-4389-a623-430763efd345":{"title":"Agentic Offensive Framework - AutoCVE","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"AutoCVE","family":"autocve","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"a99b91dd-d927-4bd5-bfc0-e264b24ae837":{"title":"Agentic Offensive Framework - BugTraceAI-WEB","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"BugTraceAI-WEB","family":"bugtraceai","category":"offensive-tool"},"confidence":"high","ports":[6869],"extract":[],"notes":[]},"866ac0d1-5d94-4e8d-ab19-48eee9d7f04d":{"title":"Agentic Offensive Framework - Cairn upstream console","author":"Shared by trusted source","identifies":{"product":"Cairn","family":"cairn","category":"offensive-tool"},"confidence":"high","ports":[8000],"extract":[],"notes":[]},"de0b1c3f-b9a8-43c7-9073-36b9f91c5a70":{"title":"Agentic Offensive Framework - Cairn","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"Cairn","family":"cairn","category":"offensive-tool"},"confidence":"medium","ports":[8081],"extract":[],"notes":[]},"937271ed-4180-442b-b5b5-fae9ef6128f4":{"title":"Offensive Tool - Cairn English Console","author":"@Syndikalist","identifies":{"product":"Cairn","family":"cairn","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"1d228a69-c115-422e-bf57-f7608b669a84":{"title":"Offensive Tool - Chufeng Agent Core web interface","author":"@Syndikalist","identifies":{"product":"Chufeng Agent Core","family":"chufeng-agent-core","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"768cfb4b-5b03-40d4-9153-672e5f2a0dd1":{"title":"Offensive Tool - Clearwing Web Interface","author":"@Syndikalist","identifies":{"product":"Clearwing","family":"clearwing","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"27cf0803-0182-4cc3-9bac-dc726b33304f":{"title":"Agentic Offensive Framework - cyber-harness","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"cyber-harness","family":"cyber-harness","category":"offensive-tool"},"confidence":"medium","ports":[8080],"extract":[],"notes":[]},"e071e3de-b440-497f-8500-2b47e37e8dec":{"title":"Offensive Tool - CyberStrike web interface","author":"@Syndikalist","identifies":{"product":"CyberStrike","family":"cyberstrike","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"b25a0154-7e7c-463f-bd4e-14a6d8517d18":{"title":"Agentic Offensive Framework - CyberStrikeAI favicon (SHA-256)","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"CyberStrikeAI","family":"cyberstrikeai","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"2876eb4d-df28-4cf0-ac9a-7b831e1d5139":{"title":"Agentic Offensive Framework - CyberStrikeAI","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"CyberStrikeAI","family":"cyberstrikeai","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"45f674f9-c2dc-4e65-b075-78b764bbc680":{"title":"Agentic Offensive Framework - CyberStrikeAI wordmark","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"CyberStrikeAI","family":"cyberstrikeai","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"551480eb-8edc-4914-a529-924577441e79":{"title":"Agentic Offensive Framework - Decepticon (Legacy Dashboard)","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"Decepticon","family":"decepticon","category":"offensive-tool"},"confidence":"high","ports":[3000],"extract":[],"notes":[]},"c79f00f2-5cd6-4a86-a887-3acb2a99876d":{"title":"Agentic Offensive Framework - DeepAudit favicon (SHA-256)","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"DeepAudit","family":"deepaudit","category":"offensive-tool"},"confidence":"high","ports":[3000],"extract":[],"notes":[]},"b1968c15-6753-4749-8530-be52d3601827":{"title":"Agentic Offensive Framework - DeepAudit","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"DeepAudit","family":"deepaudit","category":"offensive-tool"},"confidence":"medium","ports":[3000],"extract":[],"notes":[]},"62acc176-0530-4200-b102-cf4899c6ed64":{"title":"Offensive Tool - HexStrike AI Tools API","author":"@Syndikalist","identifies":{"product":"HexStrike AI Tools API","family":"hexstrike-ai","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"bba3378f-8dbb-42ca-8405-680a95063f2d":{"title":"Offensive Tool - Jiutouniao web interface","author":"@Syndikalist","identifies":{"product":"Jiutouniao","family":"jiutouniao","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"386a36b4-92a3-4a6c-9300-cb206e57ccc7":{"title":"Offensive Tool - Kestrel Agent Dashboard","author":"@Syndikalist","identifies":{"product":"Kestrel Agent Dashboard","family":"kestrel-agent","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"a30cab22-c0da-442f-93c5-70be0861f034":{"title":"Agentic Offensive Framework - LuaN1aoAgent","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"LuaN1aoAgent","family":"luan1aoagent","category":"offensive-tool"},"confidence":"high","ports":[8787],"extract":[],"notes":[]},"450817db-5d73-4293-9ac3-a14920a8eb34":{"title":"Agentic Offensive Framework - Mergen MCP","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"Mergen MCP","family":"mergen","category":"offensive-tool"},"confidence":"high","ports":[8000],"extract":[],"notes":[]},"3c2bbc3d-f7fc-40d0-91b8-46235d1608a7":{"title":"Offensive Tool - Muteki web interface","author":"@Syndikalist","identifies":{"product":"Muteki","family":"muteki","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"502aaba1-fbeb-451c-93bd-0423949f3dae":{"title":"Offensive Tool - NeuroSploit Web Interface","author":"@Syndikalist","identifies":{"product":"NeuroSploit","family":"neurosploit","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"c33efba5-f814-49a8-831a-4fd732c68a7a":{"title":"Agentic Offensive Framework - NyxStrike","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"NyxStrike","family":"nyxstrike","category":"offensive-tool"},"confidence":"high","ports":[8888],"extract":[],"notes":[]},"a3e8748c-49af-4bb7-a616-2fb33beccd8f":{"title":"Agentic Offensive Framework - open-kritt","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"open-kritt","family":"open-kritt","category":"offensive-tool"},"confidence":"high","ports":[5173],"extract":[],"notes":[]},"f4e9daf6-6591-46e7-a4db-a60736679b48":{"title":"Agentic Offensive Framework - PentAGI favicon (SHA-256)","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"PentAGI","family":"pentagi","category":"offensive-tool"},"confidence":"high","ports":[8443],"extract":[],"notes":[]},"10a77dca-7570-414e-b237-5fe2f8b62466":{"title":"Offensive Tool - PentAGI Web Interface","author":"@Syndikalist","identifies":{"product":"PentAGI","family":"pentagi","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"5adef5c1-d0ff-4e03-8738-5e6b46a307e6":{"title":"Offensive Tool - Pentest-AI Dashboard","author":"@Syndikalist","identifies":{"product":"Pentest-AI Dashboard","family":"pentest-ai","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"de681ede-b22c-4004-84c5-b3327934c4bd":{"title":"Offensive Tool - Pentest Swarm AI Local Operations Deck","author":"@Syndikalist","identifies":{"product":"Pentest Swarm AI","family":"pentest-swarm-ai","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"df8ddab0-3c1d-45e8-b568-c4c0ba86e758":{"title":"Agentic Offensive Framework - PentestCode","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"PentestCode","family":"pentestcode","category":"offensive-tool"},"confidence":"high","ports":[4096],"extract":[],"notes":[]},"91b13e8c-ad91-4663-80b8-64d7ac27358f":{"title":"Agentic Offensive Framework - RedAmon favicon (SHA-256)","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"RedAmon","family":"redamon","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"ce6d9777-bf15-4864-a7e4-4628692bf699":{"title":"Agentic Offensive Framework - RedAmon","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"RedAmon","family":"redamon","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"19a10d53-3f50-44a3-b40f-38307376785d":{"title":"Agentic Offensive Framework - RedCell","author":"Marco Pedrinazzi (@pedrinazziM)","identifies":{"product":"RedCell","family":"redcell","category":"offensive-tool"},"confidence":"medium","ports":[80,443,5183],"extract":[],"notes":[]},"8b7b1bd6-74b6-4e22-b09c-137ab13b9a6f":{"title":"Offensive Tool - sapper-v2 web interface","author":"@Syndikalist","identifies":{"product":"sapper-v2","family":"sapper","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"110ef069-1e86-4a71-a265-0efec6aaab1f":{"title":"Offensive Tool - StrikeAgent AtkBrain-Flash web interface","author":"@Syndikalist","identifies":{"product":"StrikeAgent AtkBrain-Flash","family":"strikeagent-atkbrain","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"5087162b-5f0b-49eb-8b6c-8ae0e28d2257":{"title":"Agentic Offensive Framework - Strix favicon (SHA-256)","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"Strix","family":"strix","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"808ca4a3-24b1-4359-9e17-8018263205ca":{"title":"Agentic Offensive Framework - Strix","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"Strix","family":"strix","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"df701e97-6bf6-4b18-96f9-2db4fb009cb2":{"title":"Agentic Offensive Framework - Strix viewer server","author":"Gameel Ali (@MalGamy12)","identifies":{"product":"Strix","family":"strix","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"85a729d0-f289-4a53-a768-171ccad3fbde":{"title":"Offensive Tool - T3MP3ST web interface","author":"@Syndikalist","identifies":{"product":"T3MP3ST","family":"t3mp3st","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)","sends custom probe requests: fires live only with CustomProbes=Y"]},"944607d2-ac88-45ea-aca0-47a4d3dc4d26":{"title":"Offensive Tool - VulnClaw Installed Web UI","author":"@Syndikalist","identifies":{"product":"VulnClaw","family":"vulnclaw","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"66164a7d-b785-4304-ba50-37cfac674590":{"title":"Offensive Tool - VulnClaw Web Interface","author":"@Syndikalist","identifies":{"product":"VulnClaw","family":"vulnclaw","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"f810909b-86a4-4586-b35a-d5f368850183":{"title":"Offensive Tool - Vulnerator AI web interface","author":"@Syndikalist","identifies":{"product":"Vulnerator AI","family":"vulnerator-ai","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"b94594e4-c88d-4788-9a3d-7f3e7ddf3dc6":{"title":"Agentic Offensive Framework - VulnHunter body mention","author":"Shared by trusted source","identifies":{"product":"VulnHunter","family":"vulnhunter","category":"offensive-tool"},"confidence":"low","ports":[],"extract":[],"notes":[]},"d71ed4d2-7191-4866-a7c2-6404b950a978":{"title":"Agentic Offensive Framework - VulnHunter favicon","author":"Shared by trusted source","identifies":{"product":"VulnHunter","family":"vulnhunter","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"0e062573-b0b2-49c0-af8a-868984dd9244":{"title":"Agentic Offensive Framework - VulnHunter title and body","author":"Shared by trusted source","identifies":{"product":"VulnHunter","family":"vulnhunter","category":"offensive-tool"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"0f41f09e-5203-41ef-8ad4-7c076e03ab28":{"title":"Offensive Tool - WormXGPT web interface","author":"@Syndikalist","identifies":{"product":"WormXGPT","family":"wormxgpt","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"3b1e4119-1b20-4896-9639-9974f0da9a7e":{"title":"Offensive Tool - Z3r0 web interface","author":"@Syndikalist","identifies":{"product":"Z3r0","family":"z3r0","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"1377139e-2fb5-4f02-82d5-2a17b01b857b":{"title":"Offensive Tool - ARL Web Interface","author":"Hamed Khavari","identifies":{"product":"ARL","family":"arl","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"d8b6e7ea-2fb0-42df-8fbb-b0332b9a2493":{"title":"Offensive Tool - BeEF Web Server Imitation Page","author":"Hamed Khavari","identifies":{"product":"BeEF","family":"beef","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"e7cb5302-316f-48ca-b809-61b43e762866":{"title":"Offensive Tool - BeEF Login Page","author":"Hamed Khavari","identifies":{"product":"BeEF","family":"beef","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"19073ae0-c74c-4647-a0b6-ca3a8814571a":{"title":"Offensive Tool - BloodHound CE Login Page","author":"Hamed Khavari","identifies":{"product":"BloodHound CE","family":"bloodhound","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"4762a14f-f9a0-4ff5-93c1-d5ef427d085f":{"title":"Offensive Tool - BloodHound CE Root Redirect","author":"Hamed Khavari","identifies":{"product":"BloodHound CE","family":"bloodhound","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)"]},"051a4f4c-da3f-4e1b-b04f-21909992178f":{"title":"Offensive Tool - Burp Collaborator server header","author":"Shared by trusted source","identifies":{"product":"Burp Collaborator","family":"burp-collaborator","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"5c65a633-f0b8-4e94-a925-1f2660befb88":{"title":"Offensive Tool - Chisel server","author":"Ialle Teixeira","identifies":{"product":"Chisel","family":"chisel","category":"offensive-tool"},"confidence":"medium","ports":[8080],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"6c25bfef-6959-4a95-a905-99a47f9d5f34":{"title":"Offensive Tool - frp server not-found page","author":"Ialle Teixeira","identifies":{"product":"frp","family":"frp","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"32f68688-992c-4bd3-a9a9-99d7747b8e28":{"title":"Offensive Tool - goshs server header","author":"Ialle Teixeira","identifies":{"product":"goshs","family":"goshs","category":"offensive-tool"},"confidence":"high","ports":[8000],"extract":[{"name":"version","member":"headers.server","regex":"^(?i:goshs)/v?(?P<version>[0-9][0-9A-Za-z.\\-]*)"}],"notes":[]},"465d812f-c3a2-422e-9a01-dc03b60d6841":{"title":"Offensive Tool - gowitness report server","author":"Ialle Teixeira","identifies":{"product":"gowitness","vendor":"SensePost","family":"gowitness","category":"offensive-tool"},"confidence":"high","ports":[7171],"extract":[],"notes":[]},"79102aed-b07f-4e11-a7cc-cccf9f57e5e4":{"title":"Offensive Tool - Hashtopolis Web Interface Title","author":"@Syndikalist","identifies":{"product":"Hashtopolis","family":"hashtopolis","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"258b707d-a3f4-4545-9abc-d2c2fc4d13eb":{"title":"Offensive Tool - Hetty Web Interface Title","author":"Ialle Teixeira","identifies":{"product":"Hetty","family":"hetty","category":"offensive-tool"},"confidence":"high","ports":[8080],"extract":[],"notes":[]},"688d4e4e-3f32-40fc-b7ae-c6b55795abb3":{"title":"Offensive Tool - Interactsh server landing page","author":"Shared by trusted source","identifies":{"product":"Interactsh","family":"interactsh","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"2b477e28-d38a-4ed5-beb6-d3ac071e4097":{"title":"Offensive Tool - Java Chains Web Interface","author":"Wasik-mwl","identifies":{"product":"Java Chains","family":"java-chains","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"0a328516-52c0-4976-be3a-634a27b0f455":{"title":"Offensive Tool - Metasploit web interface","author":"@Syndikalist","identifies":{"product":"Metasploit","family":"metasploit","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)","sends custom probe requests: fires live only with CustomProbes=Y"]},"344ee781-e837-4699-a350-066595a9e861":{"title":"Offensive Tool - Metasploit Pro Setup Page Title","author":"@Syndikalist","identifies":{"product":"Metasploit Pro","family":"metasploit","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"adb55f97-7b68-4b9e-a353-c0117613d7ed":{"title":"Offensive Tool - mitmproxy Proxy Authentication Realm","author":"@Syndikalist","identifies":{"product":"mitmproxy","family":"mitmproxy","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"71132ab7-4614-4527-9384-ca508a64187b":{"title":"Offensive Tool - mitmproxy server header","author":"Ialle Teixeira","identifies":{"product":"mitmproxy","family":"mitmproxy","category":"offensive-tool"},"confidence":"high","ports":[8080,8081],"extract":[{"name":"version","member":"headers.server","regex":"^(?i:mitmproxy) (?P<version>[0-9][0-9A-Za-z.\\-]*)"}],"notes":[]},"d413dd15-9d43-4bfc-9978-d8d1150c5e1e":{"title":"Offensive Tool - mitmproxy Web Interface","author":"@Syndikalist","identifies":{"product":"mitmproxy","family":"mitmproxy","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"06d9c58d-a046-4f26-ad0b-7753e7c2d8cd":{"title":"Offensive Tool - OWASP Nettacker web interface","author":"@Syndikalist","identifies":{"product":"OWASP Nettacker","family":"nettacker","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"4da6da61-bbe3-46c0-bd9f-14889af1b313":{"title":"Offensive Tool - nps server error page","author":"Ialle Teixeira","identifies":{"product":"nps","family":"nps","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"b886fe09-f291-4030-bed3-680ccc3598c6":{"title":"Offensive Tool - nps web management redirect","author":"Ialle Teixeira","identifies":{"product":"nps","family":"nps","category":"offensive-tool"},"confidence":"medium","ports":[8080],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)"]},"5e7c04ae-f5fb-4c84-b6d4-0470c5df9288":{"title":"Offensive Tool - pwndrop default redirect","author":"Ialle Teixeira","identifies":{"product":"pwndrop","family":"pwndrop","category":"offensive-tool"},"confidence":"medium","ports":[80,443],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)"]},"5bc6045c-b661-4356-acd1-eaa9107153a0":{"title":"Offensive Tool - Pywssocks server page","author":"Shared by trusted source","identifies":{"product":"Pywssocks","family":"pywssocks","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"1a18c692-76a6-47c1-9582-fe38b53fbeb4":{"title":"Offensive Tool - SnitchDNS web interface","author":"@Syndikalist","identifies":{"product":"SnitchDNS","family":"snitchdns","category":"offensive-tool"},"confidence":"high","ports":[],"extract":[],"notes":[]},"9f3aae6a-4175-4e9a-9c11-1d6de8b65d3f":{"title":"Offensive Tool - SpiderFoot favicon (SHA-256)","author":"Ialle Teixeira","identifies":{"product":"SpiderFoot","family":"spiderfoot","category":"offensive-tool"},"confidence":"high","ports":[5001],"extract":[],"notes":[]},"b8400ab9-672b-4f93-87d2-8a0fcd455bab":{"title":"Offensive Tool - SpiderFoot web interface title","author":"Ialle Teixeira","identifies":{"product":"SpiderFoot","family":"spiderfoot","category":"offensive-tool"},"confidence":"high","ports":[5001],"extract":[{"name":"version","member":"title","regex":"^(?i:SpiderFoot) v(?P<version>[0-9][0-9A-Za-z.\\-]*)"}],"notes":[]},"3a121e53-e989-4c7c-ae00-27b811541750":{"title":"Offensive Tool - sqlmap REST API server","author":"Ialle Teixeira","identifies":{"product":"sqlmap","family":"sqlmap","category":"offensive-tool"},"confidence":"medium","ports":[8775],"extract":[],"notes":[]},"69642f86-0d34-46ed-a863-078403bd7f80":{"title":"Offensive Tool - sqlmap REST API server without credentials","author":"Ialle Teixeira, Florian Roth","identifies":{"product":"sqlmap","family":"sqlmap","category":"offensive-tool"},"confidence":"medium","ports":[8775],"extract":[],"notes":[]},"8092b056-c47a-4ec6-84af-e7b719b70d2e":{"title":"Offensive Tool - updog file server page","author":"Ialle Teixeira","identifies":{"product":"updog","family":"updog","category":"offensive-tool"},"confidence":"high","ports":[9090],"extract":[],"notes":[]},"cd23f88e-970b-4823-b61b-bde9ee9764de":{"title":"Offensive Tool - uploadserver directory listing","author":"Ialle Teixeira","identifies":{"product":"uploadserver","family":"uploadserver","category":"offensive-tool"},"confidence":"high","ports":[8000],"extract":[],"notes":[]},"621abaa6-9aea-42d4-a76b-0196da1566f3":{"title":"Phishing Kit - 365-Stealer Web Interface","author":"@Syndikalist","identifies":{"product":"365-Stealer","family":"365-stealer","category":"phishing-kit"},"confidence":"high","ports":[],"extract":[],"notes":[]},"7aaf2071-2232-4f84-a7a4-f1a7fac03d6e":{"title":"Phishing Kit - 365-Stealer management page","author":"Shared by trusted source","identifies":{"product":"365-Stealer","family":"365-stealer","category":"phishing-kit"},"confidence":"high","ports":[],"extract":[],"notes":[]},"431c4c6b-4601-45d8-bfa5-63346e430078":{"title":"Phishing Kit - ClickFix Fake CAPTCHA Page","author":"@Syndikalist","identifies":{"product":"ClickFix fake CAPTCHA","family":"clickfix","category":"phishing-kit"},"confidence":"high","ports":[],"extract":[],"notes":[]},"d3e09eb4-ebc3-45e9-8b50-6edc7f3b1221":{"title":"Phishing Kit - Devilginx title","author":"Shared by trusted source","identifies":{"product":"Devilginx","family":"evilginx","category":"phishing-kit"},"confidence":"high","ports":[],"extract":[],"notes":[]},"d547098c-4754-4b94-85d6-0ad4d1b3c2db":{"title":"Phishing Kit - Evilginx and evilgophish title","author":"Shared by trusted source","identifies":{"product":"Evilginx","family":"evilginx","category":"phishing-kit"},"confidence":"medium","ports":[],"extract":[],"notes":[]},"d592118e-9155-4f7d-adef-a1a6218fd929":{"title":"Phishing Kit - Fake Chrome Update Page Hash","author":"@Syndikalist","identifies":{"product":"Fake Chrome update","family":"fake-browser-update","category":"phishing-kit"},"confidence":"high","ports":[],"extract":[],"notes":[]},"b4ee0f2e-d170-4a14-a303-ef9234a3fddc":{"title":"Phishing Kit - Gophish admin login redirect","author":"Ialle Teixeira","identifies":{"product":"Gophish","family":"gophish","category":"phishing-kit"},"confidence":"medium","ports":[3333],"extract":[],"notes":["matches a redirect: fires live only where http_client() supports disable_redirects (version 4+)"]},"a94d372e-6bd4-4ef8-a6d2-a667e2b9a1d7":{"title":"Phishing Kit - Quantum Route Redirect Admin Panel Title","author":"@Syndikalist","identifies":{"product":"Quantum Route Redirect","family":"quantum-route-redirect","category":"phishing-kit"},"confidence":"high","ports":[],"extract":[],"notes":[]},"7955172d-31bf-47d1-9019-9bfa2f6035f6":{"title":"Remote Access - Borealis RMM Web Interface","author":"@Syndikalist","identifies":{"product":"Borealis","family":"borealis","category":"remote-access","vendor":"Bunny Lab"},"confidence":"high","ports":[],"extract":[],"notes":[]},"d03866f0-9879-4bf5-a45f-f81096d78c65":{"title":"Remote Access - File Browser Default Web Interface","author":"Ialle Teixeira","identifies":{"product":"File Browser","family":"filebrowser","category":"remote-access"},"confidence":"high","ports":[8080],"extract":[],"notes":[]},"222ef86d-3fd2-4f48-badf-f6885c43fe49":{"title":"Remote Access - GLPI Agent Embedded HTTP Server","author":"@Syndikalist","identifies":{"product":"GLPI Agent","family":"glpi-agent","category":"remote-access","vendor":"GLPI Project"},"confidence":"high","ports":[],"extract":[],"notes":[]},"849397e0-9008-4413-a4ae-cc91c64d7cba":{"title":"Remote Access - Go Mini RMM Login Document","author":"@Syndikalist","identifies":{"product":"Go Mini RMM","family":"go-mini-rmm","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"9b472ae3-b33f-4222-b61c-38f30687a3b5":{"title":"Remote Access - GoTTY server header","author":"Ialle Teixeira","identifies":{"product":"GoTTY","family":"gotty","category":"remote-access"},"confidence":"high","ports":[8080],"extract":[],"notes":[]},"a659f846-8858-4f6b-a14e-da1e19a11e1f":{"title":"Remote Access - Apache Guacamole Default Web Context","author":"@Syndikalist","identifies":{"product":"Apache Guacamole","family":"guacamole","category":"remote-access","vendor":"Apache Software Foundation"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"1c8f2307-f8d8-426f-86c8-266f79c22bd0":{"title":"Remote Access - Apache Guacamole Web Application","author":"@Syndikalist","identifies":{"product":"Apache Guacamole","family":"guacamole","category":"remote-access","vendor":"Apache Software Foundation"},"confidence":"high","ports":[],"extract":[],"notes":[]},"df7e5f3f-5246-4d1d-90a9-f0f2970ee4e6":{"title":"Remote Access - Komari Monitoring Dashboard","author":"@Syndikalist","identifies":{"product":"Komari","family":"komari","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"9cccfe04-d58a-4d2e-bb35-a147d474dd32":{"title":"Remote Access - MeshCentral Stock Favicon (SHA-256)","author":"@Syndikalist","identifies":{"product":"MeshCentral","family":"meshcentral","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"5950b1df-1dee-47d4-a07b-0b88f860d7fc":{"title":"Remote Access - MeshCentral Default Page Title","author":"Ialle Teixeira","identifies":{"product":"MeshCentral","family":"meshcentral","category":"remote-access"},"confidence":"high","ports":[443],"extract":[],"notes":[]},"c51de877-b21e-4a2b-9d65-41197a1da1c8":{"title":"Remote Access - Nezha Official Dashboard Theme","author":"@Syndikalist","identifies":{"product":"Nezha","family":"nezha","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"1d084ac0-037f-4829-a74c-7170c62b6b82":{"title":"Remote Access - Opale RMM Web Console","author":"@Syndikalist","identifies":{"product":"Opale","family":"opale","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"9b6fb121-db36-45b7-a021-4536658aacf2":{"title":"Remote Access - Remotely Web Interface","author":"@Syndikalist","identifies":{"product":"Remotely","family":"remotely","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"e95c526a-2291-4df1-baee-102b19763327":{"title":"Remote Access - RustDesk Server Pro Console Page","author":"@Syndikalist","identifies":{"product":"RustDesk Server Pro","family":"rustdesk-server-pro","category":"remote-access","vendor":"RustDesk"},"confidence":"high","ports":[],"extract":[],"notes":[]},"4d6b217d-44f1-4621-ab8c-12c4eb632034":{"title":"Remote Access - RustDesk Server Pro Packaged Console Path","author":"@Syndikalist","identifies":{"product":"RustDesk Server Pro","family":"rustdesk-server-pro","category":"remote-access","vendor":"RustDesk"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"0c6b8d8b-5b50-41df-a06c-ffb85cbfbe6a":{"title":"Remote Access - ShellHub Community Edition","author":"@Syndikalist","identifies":{"product":"ShellHub Community","family":"shellhub","category":"remote-access","vendor":"ShellHub"},"confidence":"high","ports":[],"extract":[],"notes":["sends custom probe requests: fires live only with CustomProbes=Y"]},"36367a44-a911-45b6-a6de-ca94f9f4cf62":{"title":"Remote Access - Shell In A Box Web Terminal Title","author":"@Syndikalist","identifies":{"product":"Shell In A Box","family":"shellinabox","category":"remote-access"},"confidence":"high","ports":[4200],"extract":[],"notes":[]},"b0e05ee8-683e-456c-ac25-46498aa6b3f3":{"title":"Remote Access - TightVNC Xvnc Java Viewer Page","author":"@Syndikalist","identifies":{"product":"TightVNC","family":"tightvnc","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"51534934-be83-432e-a3ee-7062c6c4a9f4":{"title":"Remote Access - ttyd Web Terminal Server Header","author":"Ialle Teixeira","identifies":{"product":"ttyd","family":"ttyd","category":"remote-access"},"confidence":"high","ports":[7681],"extract":[{"name":"version","member":"headers.server","regex":"^(?i:ttyd)/(?P<version>[0-9][0-9.]*)"}],"notes":[]},"5c8e1cd5-c364-4d62-b3f4-ba64bc2f6458":{"title":"Remote Access - UltraVNC Embedded WebViewer","author":"@Syndikalist","identifies":{"product":"UltraVNC","family":"ultravnc","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"d9caadcd-4f31-4d5e-9cbd-0501d45205f0":{"title":"Remote Access - websockify (noVNC) Server Header","author":"Ialle Teixeira","identifies":{"product":"websockify","family":"websockify","category":"remote-access"},"confidence":"high","ports":[6080],"extract":[],"notes":[]},"b4f61d83-9dcf-46d8-8ff8-961d77f0e095":{"title":"Remote Access - WebSSH client page","author":"Ialle Teixeira","identifies":{"product":"WebSSH","family":"webssh","category":"remote-access"},"confidence":"high","ports":[8888],"extract":[],"notes":[]},"122ce2f8-62cc-4fd6-9a3b-44f895bea004":{"title":"Remote Access - Xpra HTML5 Client Pages","author":"@Syndikalist","identifies":{"product":"Xpra","family":"xpra","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"65ed865f-7501-4713-9eee-9968e9d7974f":{"title":"Remote Access - Xpra HTTP and WebSocket Server Headers","author":"@Syndikalist","identifies":{"product":"Xpra","family":"xpra","category":"remote-access"},"confidence":"high","ports":[],"extract":[],"notes":[]},"4e011f9f-136a-4f76-94cf-1c36716d587d":{"title":"Web Server - Caddy Server Header","author":"Ialle Teixeira","identifies":{"product":"Caddy","family":"caddy","category":"web-server"},"confidence":"high","ports":[],"extract":[],"notes":[]},"a3488ab6-9569-4e03-89bd-b7cf697813de":{"title":"Web Server - Dufs Versioned Assets Path","author":"Ialle Teixeira","identifies":{"product":"Dufs","family":"dufs","category":"web-server"},"confidence":"high","ports":[5000],"extract":[{"name":"version","member":"body","regex":"/__dufs_v(?P<version>[0-9][0-9A-Za-z.\\-]*)__/"}],"notes":[]},"70ef9995-4933-4ded-95d6-0ac02a2dc6f4":{"title":"Web Server - miniserve Directory Listing Assets","author":"Ialle Teixeira","identifies":{"product":"miniserve","family":"miniserve","category":"web-server"},"confidence":"high","ports":[8080],"extract":[],"notes":[]},"c32b2d0d-c6c8-4fa7-b1b0-ada5fa177136":{"title":"Web Server - nginx Default Welcome Page","author":"Ialle Teixeira","identifies":{"product":"nginx","vendor":"F5","family":"nginx","category":"web-server"},"confidence":"high","ports":[],"extract":[{"name":"version","member":"headers.server","regex":"^nginx/(?P<version>[0-9][0-9.]*)"}],"notes":[]},"b79a4a6c-5a7f-407e-84fa-c7c649af2923":{"title":"Web Server - Python http.server Server Header","author":"Ialle Teixeira","identifies":{"product":"Python http.server","vendor":"Python Software Foundation","family":"python-http-server","category":"web-server"},"confidence":"high","ports":[8000],"extract":[{"name":"python","member":"headers.server","regex":"Python/(?P<python>[0-9][0-9A-Za-z.+\\-]*)"}],"notes":[]},"89b505e5-1ac3-47fe-b847-466addb83094":{"title":"Web Server - Apache Tomcat Default ROOT Page","author":"Ialle Teixeira","identifies":{"product":"Tomcat","vendor":"Apache Software Foundation","family":"tomcat","category":"web-server"},"confidence":"high","ports":[8080],"extract":[{"name":"version","member":"title","regex":"^(?i:Apache Tomcat)/(?P<version>[0-9][0-9A-Za-z.\\-]*)"}],"notes":[]},"6e4640b9-faa7-4888-ad0a-44f889e44381":{"title":"Web Server - Tor Project exit notice page","author":"@Syndikalist","identifies":{"product":"Tor Project exit notice page","vendor":"Tor Project","family":"tor-exit-notice","category":"web-server"},"confidence":"high","ports":[],"extract":[],"notes":[]}},"probes":{"pdfdcfc2d5dab":{"method":"GET","path":"/dashboard"},"p7ba493e25f2b":{"method":"GET","path":"/pdown"},"pfa1f8f92b2e0":{"method":"GET","path":"/login"},"pfb914160f88a":{"method":"GET","path":"/new/login"},"p65e9f997aa10":{"method":"GET","path":"/version"},"p52500eaa195f":{"method":"GET","path":"/api/health"},"pdfcc16f46c91":{"method":"GET","path":"/login/"},"p2a62b874ef44":{"method":"GET","path":"/openapi.json"},"pef5153779a15":{"method":"GET","path":"/_next/static/chunks/4384baud_6ozc.css"},"pd4f874e5b423":{"method":"GET","path":"/_next/static/chunks/33cj8z03rhzhn.css"},"p4f11573afeb7":{"method":"GET","path":"/_next/static/chunks/21_ph5otuqxv2.css"},"p674eb7d10a35":{"method":"GET","path":"/_next/static/chunks/3ij6fl1kqv7_b.css"},"p0a248b2de28c":{"method":"GET","path":"/_next/static/css/eba9231147484ecf.css"},"pce6521efd6f8":{"method":"GET","path":"/_next/static/chunks/2ks5kxw4iystr.css"},"p4c35f9fff657":{"method":"GET","path":"/_next/static/chunks/2qc_y9g_-62l-.css"},"p33eda44790c7":{"method":"GET","path":"/_next/static/chunks/0ssdcatqoq6i-.css"},"p7a53cefca793":{"method":"GET","path":"/_next/static/chunks/3em9qoz6fv46y.css"},"pae832f255809":{"method":"GET","path":"/_next/static/chunks/1w2j12qeluzit.css"},"pa6c9e14e1c80":{"method":"GET","path":"/_next/static/chunks/3hq2fsi98ozj1.css"},"p60d1d952a7d3":{"method":"GET","path":"/health"},"pb57ba15e9e61":{"method":"GET","path":"/dashboard/"},"p9eafd98facda":{"method":"GET","path":"/ui/"},"paf4473adaeb8":{"method":"GET","path":"/ui/authentication"},"p50db0c4e749e":{"method":"GET","path":"/ui/login"},"p10ac627bf983":{"method":"GET","path":"/guacamole/"},"p676fb3bc7113":{"method":"GET","path":"/static/index.html"},"p826708807066":{"method":"GET","path":"/config.json"}},"tests":[]}

sources:
  - query: |
      LET Sidecar <= parse_json(data=AtharSidecar)
      LET Rules <= split(string=AtharRules, sep_string="\n---\n")
      LET TLSHint = "(?i)(http request to an https server|plain http request was sent to https|speak plain http to an ssl)"

      -- Athar "extract": named regex groups read from the matched event.
      LET Extract(Meta, H) = to_dict(item={
          SELECT name AS _key,
                 get(item=parse_string_with_regex(
                         string=get(item=H, member=member, default=""),
                         regex=regex),
                     field=name) AS _value
          FROM foreach(row=Meta.extract)
          WHERE _value
      })

      -- Header map -> lowercase names; repeated headers stay a list (spec).
      LET NormHeaders(Hdrs) = to_dict(item={
          SELECT lowcase(string=_key) AS _key,
                 if(condition=len(list=_value) = 1, then=_value[0], else=_value) AS _value
          FROM items(item=parse_json(data=serialize(item=Hdrs)))
      })

      LET Unescape(S) = regex_transform(source=S,
          map=dict(`&lt;`="<", `&gt;`=">", `&quot;`='"',
                   `&#39;`="'", `&#x27;`="'", `&nbsp;`=" ", `&amp;`="&"))
      LET Trim(S) = regex_replace(re="^\\s+|\\s+$", replace="", source=S)

      LET Title(Body) = Trim(S=regex_replace(re="\\s+", replace=" ",
          source=Unescape(S=parse_string_with_regex(
              string=Body, regex="(?is)<title[^>]*>(?P<T>.*?)</title>").T)))

      -- The http part of an Athar event, from one http_client() response.
      LET HttpEvent(R, H, C) = dict(status_code=R,
          title=Title(Body=C),
          body=C,
          body_sha256=hash(path=C, accessor="data").SHA256,
          headers=NormHeaders(Hdrs=H))

      -- Listening TCP sockets, one row per bind address and port.
      LET Listeners = SELECT Laddr.IP AS BindIP, Laddr.Port AS Port,
                             Pid
        FROM netstat()
        WHERE Status = "LISTEN"
          AND str(str=Laddr.Port) =~ PortRegex
          AND NOT str(str=Laddr.Port) =~ ExcludePortRegex
        GROUP BY BindIP, Port

      -- Where to connect from the endpoint, and how exposed the socket is.
      LET Targets = SELECT *,
          if(condition=BindIP in ("0.0.0.0", "", "*"), then="127.0.0.1",
            else=if(condition=BindIP = "::", then="[::1]",
              else=if(condition=BindIP =~ ":", then="[" + BindIP + "]", else=BindIP))) AS Host,
          if(condition=BindIP =~ "^(127\\.|::1$)", then="loopback-only",
            else=if(condition=BindIP in ("0.0.0.0", "::", "", "*"), then="all-interfaces",
              else="specific-interface")) AS Exposure
        FROM Listeners

      -- version() returns NULL for a plugin the build doesn't have.
      LET HasPlugin(Name) = format(format="%v", args=[version(plugin=Name)]) =~ "^[0-9]+$"

      -- http_client() version 4+ can stop at the first response, as the Athar
      -- spec's probe does. Older builds reject the argument, so only pass it
      -- when it exists.
      LET NoRedirects <= NOT FollowRedirects AND HasPlugin(Name="http_client")
                         AND version(plugin="http_client") >= 4

      -- disable_redirects is only passed where http_client() has it (see
      -- NoRedirects), so releases without it may flag the call:
      // linter: invalid_arg:"disable_redirects"
      LET Get(U) = SELECT * FROM if(condition=NoRedirects,
        then={
          SELECT Url, Response, Headers, Content
          FROM http_client(url=U, method="GET", skip_verify=TRUE,
                           user_agent=UserAgent, disable_redirects=TRUE)
        },
        else={
          SELECT Url, Response, Headers, Content
          FROM http_client(url=U, method="GET", skip_verify=TRUE, user_agent=UserAgent)
        })

      -- Plain HTTP first; HTTPS only when the reply looked like TLS (a TLS
      -- alert instead of HTTP, or the server asking for HTTPS).
      LET ProbeOne(Host, Port) = SELECT * FROM foreach(
          row={ SELECT * FROM Get(U=format(format="http://%v:%v/", args=[Host, Port])) },
          query={
            SELECT * FROM if(
              condition=ProbeHTTPS AND (Content =~ TLSHint OR
                (NOT Headers AND Content =~ "malformed HTTP response")),
              then={ SELECT * FROM Get(U=format(format="https://%v:%v/", args=[Host, Port])) },
              else={ SELECT Url, Response, Headers, Content FROM scope() })
          })

      -- One probe result per listener: an HTTP response, or the failure.
      LET Probes = SELECT * FROM foreach(row={ SELECT * FROM TargetList WHERE NOT Skip }, workers=5, query={
          SELECT Pid, BindIP, Host, Port, Exposure, Url AS ProbedUrl,
                 Response, Headers, Content
          FROM ProbeOne(Host=Host, Port=Port)
      })

      -- What a failed probe tells us about the service, in a few words.
      LET ProbeFailure(C) = if(
          condition=C =~ "certificate required|bad certificate|certificate_required",
          then="client certificate required",
          else=if(condition=C =~ "malformed HTTP response|first record does not look like a TLS handshake|server gave HTTP response",
          then="not HTTP",
          else=if(condition=C =~ "connection refused|actively refused", then="connection refused",
          else=if(condition=C =~ "connection reset|forcibly closed|connection was aborted", then="connection reset",
          else=if(condition=C =~ "(?i)timeout|deadline exceeded", then="timeout",
          else=if(condition=C =~ "EOF", then="closed without a response",
          else=if(condition=C =~ "x509|certificate", then="TLS certificate problem",
          else="probe failed")))))))

      LET Scheme(U) = regex_replace(source=U, re="^(https?)://.*$", replace="$1")
      LET BaseOf(U) = regex_replace(source=U, re="^(https?://[^/]+).*$", replace="$1")

      -- ----------------------------------------------------------- Favicons
      -- As the Athar scanner does: the first <link> whose rel has the token "icon",
      -- if it points at this service; otherwise /favicon.ico.
      LET Attr(Tag, Name) = parse_string_with_regex(string=Tag,
          regex='''(?is)\b''' + Name + '''\s*=\s*(?:"(?P<A>[^"]*)"|'(?P<B>[^']*)'|(?P<C>[^\s>]+))''')
      LET AttrValue(M) = Unescape(S=if(condition=M.A, then=M.A,
                                    else=if(condition=M.B, then=M.B, else=M.C)))
      LET IconRefs(Body) = SELECT Trim(S=AttrValue(M=Attr(Tag=Tag, Name="href"))) AS Href
        FROM foreach(row=split(string=Body, sep="(?i)<link\\b"), query={
          SELECT parse_string_with_regex(string=_value, regex="(?s)^(?P<Tag>[^>]*)>").Tag AS Tag
          FROM scope()
        })
        WHERE Tag AND AttrValue(M=Attr(Tag=Tag, Name="rel")) =~ "(?i)(^|\\s)icon(\\s|$)"
        LIMIT 1

      LET RefParts(Ref) = parse_string_with_regex(string=Ref,
          regex="^(?:(?P<Scheme>[A-Za-z][A-Za-z0-9+.-]*):)?(?://(?P<Auth>[^/?#]*))?(?P<Path>[^?#]*)(?:\\?(?P<Query>[^#]*))?")
      LET AuthParts(A) = parse_string_with_regex(string=A,
          regex="^(?:[^@]*@)?(?P<H>\\[[^\\]]*\\]|[^:]*)(?::(?P<P>[0-9]*))?$")
      LET Bare(H) = lowcase(string=regex_replace(source=H, re="^\\[|\\]$", replace=""))
      LET OtherService(A, Host, Port) = Bare(H=AuthParts(A=A).H) != Bare(H=Host)
          OR (AuthParts(A=A).P AND AuthParts(A=A).P != str(str=Port))
      LET IconPath(U, Host, Port) = if(
          condition=NOT U.Path OR (U.Auth AND OtherService(A=U.Auth, Host=Host, Port=Port)),
          then="/favicon.ico",
          else=if(condition=U.Path =~ "^/", then=U.Path, else="/" + U.Path)
               + if(condition=U.Query, then="?" + U.Query, else=""))

      -- A data: URI carries the icon itself (base64 only).
      LET DataIcon(Ref) = parse_string_with_regex(string=Ref, regex="(?is)^data:(?P<Meta>[^,]*),(?P<Data>.*)$")
      LET IsBase64Icon(Ref) = Ref =~ "(?i)^data:" AND DataIcon(Ref=Ref).Meta =~ "(?i);base64$"
      LET FetchIcon(U) = SELECT Content FROM Get(U=U) WHERE Response = 200 LIMIT 1
      LET IconBytes(Base, Ref, Host, Port) = if(
          condition=IsBase64Icon(Ref=Ref),
          then=base64decode(string=regex_replace(source=DataIcon(Ref=Ref).Data, re="\\s+", replace="")),
          else=FetchIcon(U=Base + if(condition=NOT Ref OR Ref =~ "(?i)^data:", then="/favicon.ico",
                                    else=IconPath(U=RefParts(Ref=Ref), Host=Host, Port=Port)))[0].Content)
      LET IconHashes(H) = dict(md5=H.MD5, sha256=H.SHA256)
      LET HashIcon(B) = if(condition=B, then=IconHashes(H=hash(path=B, accessor="data")))
      LET Favicon(Base, Body, Host, Port) = HashIcon(
          B=IconBytes(Base=Base, Ref=IconRefs(Body=Body)[0].Href, Host=Host, Port=Port))

      -- ------------------------------------------------------ Custom probes
      -- Each distinct request once per service, keyed as in the rewritten
      -- rules (probes.<key>.http.<field>).
      LET ProbeDefs <= SELECT _key AS Key, _value.path AS Path
        FROM items(item=Sidecar.probes)
      LET CustomFor(Base) = to_dict(item={
          SELECT Key AS _key, dict(http=HttpEvent(R=Response, H=Headers, C=Content)) AS _value
          FROM foreach(row=ProbeDefs, query={
            SELECT Key, * FROM Get(U=Base + Path) WHERE Headers LIMIT 1
          })
        })

      -- Process owning the socket: pslist() where the build has it (all
      -- platforms since Velociraptor #5195), ps on older macOS builds.
      LET HostInfo <= SELECT OS FROM info()
      LET HavePslist <= HasPlugin(Name="pslist")
      -- On macOS pslist() reports the executable path as Name; keep Name
      -- the short process name on every platform (Exe has the full path).
      LET ProcPslist(P) = SELECT basename(path=Name) AS Name, Exe, CommandLine, Username
        FROM pslist(pid=P)
      LET PsOut(P, F) = SELECT Stdout FROM execve(
          argv=["ps", "-ww", "-o", F + "=", "-p", format(format="%v", args=P)])
      -- Cached per pid and field: each process is asked once per collection.
      LET Ps(P, F) = cache(name="athar_ps", key=format(format="%v|%v", args=[P, F]),
          func=regex_replace(re="^\\s+|\\s+$", replace="",
                             source=PsOut(P=P, F=F)[0].Stdout))
      LET ProcDarwin(P) = dict(Name=basename(path=Ps(P=P, F="comm")),
                               Exe=Ps(P=P, F="comm"),
                               CommandLine=Ps(P=P, F="command"),
                               Username=Ps(P=P, F="user"))
      LET ProcNameOf(P) = cache(name="athar_pn", key=str(str=P),
          func=lowcase(string=Proc(P=P).Name))

      -- Why a listener is not probed ("" = probe it).
      LET WinRpcProcess = "^(lsass|wininit|services|spoolsv|mqsvc)\\.exe$"
      LET SkipReason(Pid, Port) = if(condition=NOT Pid OR Pid <= 0, then="",
          else=if(condition=ExcludeProcessRegex AND ProcNameOf(P=Pid) =~ ExcludeProcessRegex,
                  then="excluded process",
          else=if(condition=SkipWindowsRpc AND HostInfo[0].OS = "windows"
                    AND (ProcNameOf(P=Pid) =~ WinRpcProcess
                         OR (ProcNameOf(P=Pid) = "svchost.exe" AND Port >= 49152)),
                  then="Windows RPC service", else="")))

      LET Proc(P) = if(condition=NOT P OR P <= 0, then=NULL,
                       else=if(condition=HavePslist, then=ProcPslist(P=P)[0],
                               else=ProcDarwin(P=P)))

      -- ------------------------------------------------- Container attribution
      LET IsLinux <= HostInfo[0].OS = "linux"
      LET Sockets = SELECT OSPath.String AS Socket
        FROM glob(globs=DockerSocketGlobs.Glob)

      LET ContainersFrom(S) = SELECT * FROM foreach(
          row={ SELECT parse_json_array(data=Content) AS L
                FROM http_client(url=S + ":unix/containers/json")
                WHERE Response = 200 },
          query={ SELECT * FROM foreach(row=L) })

      -- One row per container, deduplicated across sockets that reach the
      -- same engine (e.g. /var/run/docker.sock and ~/.docker/run/docker.sock).
      LET Containers <= SELECT * FROM if(
          condition=ContainerAttribution AND NOT SelfTest,
          then={
            SELECT Id, Ports,
                   dict(Id=format(format="%.12s", args=Id),
                        Name=regex_replace(re="^/", replace="", source=Names[0]),
                        Image=Image, State=State,
                        ComposeProject=get(item=Labels, field="com.docker.compose.project"),
                        ComposeService=get(item=Labels, field="com.docker.compose.service"),
                        Socket=Socket) AS Info
            FROM foreach(row=Sockets, query={ SELECT *, Socket FROM ContainersFrom(S=Socket) })
            GROUP BY Id
          })

      -- Published host port -> container (plus the port inside it).
      LET PortMap <= to_dict(item={
          SELECT str(str=PublicPort) AS _key,
                 Info + dict(ContainerPort=PrivatePort) AS _value
          FROM foreach(row=Containers, query={
            -- Unpublished ports have no PublicPort (or IP), so read the
            -- fields with get() rather than as columns.
            SELECT Info,
                   get(item=_value, field="PublicPort") AS PublicPort,
                   get(item=_value, field="PrivatePort") AS PrivatePort,
                   get(item=_value, field="Type") AS Type
            FROM items(item=Ports)
          })
          WHERE PublicPort AND Type = "tcp"
      })

      -- Full container id -> container (for the cgroup path on Linux).
      LET ById <= to_dict(item={ SELECT Id AS _key, Info AS _value FROM Containers })

      LET CgroupId(P) = parse_string_with_regex(
          string=read_file(filename=format(format="/proc/%v/cgroup", args=P), length=4096),
          regex="(?P<Id>[0-9a-f]{64})").Id

      LET ContainerFor(Port, Pid) = if(
          condition=get(item=PortMap, field=str(str=Port)),
          then=get(item=PortMap, field=str(str=Port)),
          else=if(condition=IsLinux AND Pid AND CgroupId(P=Pid),
                  then=get(item=ById, field=CgroupId(P=Pid),
                           default=dict(Id=format(format="%.12s", args=CgroupId(P=Pid))))))

      -- Probe once; nothing is probed in SelfTest mode.
      LET TargetList <= SELECT *, SkipReason(Pid=Pid, Port=Port) AS Skip
        FROM if(condition=NOT SelfTest, then=Targets)
      LET ProbeList <= SELECT * FROM if(condition=NOT SelfTest, then=Probes)

      -- One Athar-shaped event per listener that answered HTTP, with its
      -- favicon hashes and custom probe responses.
      LET EventList <= SELECT * FROM foreach(row=ProbeList, workers=5, query={
          SELECT Pid, BindIP, Port, Exposure, ProbedUrl,
                 HttpEvent(R=Response, H=Headers, C=Content)
                   + dict(favicon=if(condition=FaviconHashes,
                       then=Favicon(Base=BaseOf(U=ProbedUrl), Body=Content, Host=Host, Port=Port))) AS http,
                 if(condition=CustomProbes, then=CustomFor(Base=BaseOf(U=ProbedUrl))) AS probes
          FROM scope()
          WHERE Headers
        })

      LET Fingerprints <= SELECT
          _Rule.Title AS Rule,
          get(item=Sidecar.rules, field=_Rule.ID).author AS Author,
          get(item=Sidecar.rules, field=_Rule.ID).identifies AS Identifies,
          get(item=Sidecar.rules, field=_Rule.ID).confidence AS Confidence,
          Extract(Meta=get(item=Sidecar.rules, field=_Rule.ID), H=http) AS Extracted,
          Exposure, BindIP, Port, ProbedUrl, Scheme(U=ProbedUrl) AS Probe,
          http.status_code AS Status, http.title AS Title, if(condition=http.headers.server, then=join(array=http.headers.server, sep=", ")) AS Server,
          Pid, Proc(P=Pid) AS Process,
          ContainerFor(Port=Port, Pid=Pid) AS Container,
          _Rule.ID AS RuleId,
          get(item=Sidecar.rules, field=_Rule.ID).notes AS RuleNotes,
          format(format="%v|%v", args=[BindIP, Port]) AS _Key
        FROM sigma(rules=Rules,
                   log_sources=sigma_log_sources(`*/athar/http`={ SELECT * FROM EventList }),
                   debug=Debug)

      LET Unmatched = SELECT "(no rule matched)" AS Rule, Exposure, BindIP, Port, ProbedUrl,
          Scheme(U=ProbedUrl) AS Probe,
          http.status_code AS Status, http.title AS Title, if(condition=http.headers.server, then=join(array=http.headers.server, sep=", ")) AS Server,
          Pid, Proc(P=Pid) AS Process,
          ContainerFor(Port=Port, Pid=Pid) AS Container
        FROM EventList
        WHERE NOT format(format="%v|%v", args=[BindIP, Port]) in Fingerprints._Key

      -- Listeners that did not answer HTTP. Reported as results rather
      -- than log lines: a logged TLS error would mark the collection as
      -- failed, and "requires a client certificate" is a finding anyway.
      LET Failures = SELECT "(probe failed)" AS Rule, Exposure, BindIP, Port, ProbedUrl,
          ProbeFailure(C=Content) AS Probe, Content AS ProbeError,
          Pid, Proc(P=Pid) AS Process,
          ContainerFor(Port=Port, Pid=Pid) AS Container
        FROM ProbeList
        WHERE NOT Headers

      LET NotProbed = SELECT "(not probed)" AS Rule, Exposure, BindIP, Port,
          Skip AS Probe, Pid, Proc(P=Pid) AS Process,
          ContainerFor(Port=Port, Pid=Pid) AS Container
        FROM TargetList
        WHERE Skip

      -- ---------------------------------------------------------- SelfTest
      LET TestEvents = SELECT rule_id AS TestRuleId, name AS TestName,
             expect AS Expect, extracted AS WantExtract, event.http AS http,
             event.probes AS probes
        FROM foreach(row=Sidecar.tests)

      LET TestHits <= SELECT format(format="%v|%v", args=[TestRuleId, TestName]) AS K
        FROM if(condition=SelfTest, then={
          SELECT * FROM sigma(rules=Rules,
              log_sources=sigma_log_sources(`*/athar/http`={ SELECT * FROM TestEvents }),
              debug=Debug)
          WHERE _Rule.ID = TestRuleId
        })

      LET SelfTestResults = SELECT
          get(item=Sidecar.rules, field=TestRuleId).title AS Rule,
          get(item=Sidecar.rules, field=TestRuleId).author AS Author,
          TestName, Expect,
          format(format="%v|%v", args=[TestRuleId, TestName]) in TestHits.K AS Matched,
          Extract(Meta=get(item=Sidecar.rules, field=TestRuleId), H=http) AS Extracted,
          WantExtract
        FROM TestEvents

      SELECT * FROM if(condition=SelfTest,
        then={
          SELECT Rule, Author, TestName, Expect, Matched,
                 (Expect = "match") = Matched AND
                   (NOT Matched OR NOT WantExtract OR
                    serialize(item=Extracted) = serialize(item=WantExtract)) AS Pass,
                 Extracted, WantExtract
          FROM SelfTestResults
        },
        else={
          SELECT * FROM chain(
            a={ SELECT * FROM Fingerprints },
            b={ SELECT * FROM if(condition=AlsoUnmatched, then=Unmatched) },
            c={ SELECT * FROM if(condition=AlsoUnmatched, then=Failures) },
            d={ SELECT * FROM if(condition=AlsoUnmatched, then=NotProbed) })
        })
````



