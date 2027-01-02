---
icon: book-open
title: Notebooks
date: 2021-06-11T15:32:04Z
last_reviewed: 2026-06-10
draft: false
weight: 35
aliases:
  - "/docs/vql/notebooks/"
summary: |
  Notebooks are interactive collaborative documents which can interleave
  markdown and VQL queries to create an interactive report. Notebooks
  are typically used to track and post process one or more hunts or
  collaborate on an investigation.
description: |
  Notebooks are interactive collaborative documents which can interleave
  markdown and VQL queries to create an interactive report. Notebooks
  are typically used to track and post process one or more hunts or
  collaborate on an investigation.
---

Notebooks are interactive collaborative workspaces that combine
markdown text with live VQL queries in a single document. They let you
build reports that can be updated as new results arrive, post-process
the results of hunts and collections, and collaborate with other users
on an investigation.

> [!TIP]
> If you prefer to learn by doing, try the
> [Creating Your First Notebook](/docs/notebooks/creating-your-first-notebook/)
> walkthrough.

A notebook is made up of **cells**. Each cell is either a `Markdown`
cell (for formatted text, headings, and prose content) or a `VQL` cell
(for queries). The cells appear as a seamless document until you click
one to bring it into focus, at which point its editing controls
appear. You can add, remove, reorder, and change the type of any cell
at any time.

![Notebook cell without focus - no decorations visible](notebook_edit1.svg)

When editing a VQL cell, the GUI offers context-sensitive suggestions
as you type. Plugins that can only appear after a `FROM` clause are
only suggested when the cursor is positioned after one. You can always
press "?" to see all available completions.

![VQL auto-suggestions](autosuggest.png)

## Types of notebooks

Velociraptor creates several kinds of notebooks, each serving a
different purpose.

- **Global Notebooks** - created manually by users. Free-form
  documents that can contain any combination of markdown and VQL. They
  remain in the notebook list until deleted. Only visible to their
  creator unless explicitly
  [shared](/docs/notebooks/sharing/) with others.

- **Hunt notebooks** - created automatically when you view the
  notebook tab of a hunt. Lets you post-process the hunt's results
  using VQL queries that can aggregate data across all clients in the
  hunt.

- **Flow notebooks** (also called collection notebooks) - created
  automatically when you view the notebook tab of a client collection.
  Lets you explore the results of a single artifact collection.

- **Event notebooks** - created automatically when you view an event
  monitoring session.

For hunt, flow, and event notebooks, the server checks whether the
collected artifact includes a `notebook` section in its definition. If
it does, the notebook is populated with the custom cells from that
section. Otherwise, a default cell is created that simply queries the
artifact's results.

![Example: flow notebook](timeline_prefetch.png)

Unlike Global Notebooks, automatic notebooks are visible to all users
in the org without requiring explicit sharing. Any user with the
`NOTEBOOK_EDITOR` permission (included in the `investigator` role and
above) can modify them.

## Notebook-scoped variables

In automatically generated notebooks (hunt, flow, or event notebooks),
variables such as `StartTime`, `EndTime`, `ClientId`, `FlowId`, and
the artifact name are populated in the notebook's runtime environment.

This allows plugins such as `source()` to retrieve the correct results
(e.g. collection data in a flow notebook, or hunt data in a hunt
notebook) without needing you to explicitly pass it all the function
arguments.

## Notebook creation from templates

Every notebook is created from a **notebook template**. Templates are
artifacts of type `NOTEBOOK`. They define the initial set of cells,
any parameters the user must fill in, and optional tools or column
formatting. When a user creates a new notebook, the template's VQL
cells are calculated immediately, one at a time, before the notebook
appears in the GUI. After that, the notebook behaves like any other —
the template is only used for initial setup.

For a complete reference on writing notebook templates, see the
[Notebook Templates](/docs/notebooks/templates/) page.

## Notebook sharing and collaboration

Global Notebooks are private by default. Only the creator can see
them in the notebook list. You can share a notebook with all users by
making it public, or share it with specific users by adding them as
collaborators.

Sharing controls visibility in the GUI, but data inside a notebook is
still accessible via VQL to any user who knows the notebook and cell
IDs. This means the shared/private setting is a convenience feature,
**not a security boundary**. See the
[Notebook Sharing](/docs/notebooks/sharing/) page for details.

## Full-screen mode

Notebooks can be switched to full-screen mode via the notebook toolbar.
This is useful when working with large tables, as it lets the notebook
take up the full width of the browser window. You can return to the
pane view by clicking the collapse button at the upper right.

![Full screen notebook](fullscreen.png)




## Running artifacts in a notebook

A VQL cell can call an artifact directly, in the same way as any
other VQL query. This is useful for running server artifacts,
testing an artifact's logic, or post-processing results without
leaving the notebook.

Notebooks run on the server, so an artifact called from a notebook
also runs on the server — locally, rather than on a client. Calling
a client artifact from a notebook does not schedule a collection on
any endpoint, and the results describe the server itself. For
example, this query returns information about the server host:

```vql
SELECT * FROM Artifact.Generic.Client.Info()
```

To run an artifact from a notebook:

1. Open a notebook, or create one by following the
   [Creating Your First Notebook](/docs/notebooks/creating-your-first-notebook/)
   walkthrough, and add a VQL cell.
2. Call the artifact as if it were a VQL plugin, by prefixing its
   name with `Artifact.`:

   ```vql
   SELECT * FROM Artifact.ArtifactName()
   ```

3. Run the cell. The artifact's results are shown in the cell, just
   like the results of any other VQL query, and later cells can
   query or post-process them further.

You can select individual columns, and if the artifact has multiple
[sources](/docs/vql/artifacts/calling/#sources) you can run just
one of them with the `source` argument:

```vql
SELECT Hostname, OS, Platform
FROM Artifact.Generic.Client.Info(source='BasicInformation')
```

If you do not specify a source, all of the artifact's sources run
and their results are concatenated into a single table.
[Parameters](/docs/artifacts/parameters/) for the called artifact
are passed as keyword arguments, for example
`Artifact.ArtifactName(parameter1='value1')`. See
[Calling artifacts from VQL](/docs/vql/artifacts/calling/#parameters)
for the full syntax.

A few things to keep in mind when running artifacts this way:

- The artifact runs on the server, so a platform-specific client
  artifact (for example a Windows artifact called from a notebook
  on a Linux server) may return no rows at all. It never collects
  from your clients. To collect an artifact from clients, use the
  [collect_client](/vql_reference/server/collect_client/) plugin
  for a single client, or the [hunt](/vql_reference/server/hunt/)
  function to target multiple clients.
- [Preconditions](/docs/vql/artifacts/calling/#preconditions) in
  the called artifact are not evaluated by default. Pass
  `preconditions=TRUE` if you want them to apply.
- Because no collection lifecycle is started, collection limits
  such as `max_rows` do not apply to artifacts called from a
  notebook.
