---
icon: pencil
title: Guidelines for prose (written content)
date: 2024-12-01
weight: 30
last_reviewed: 2026-04-29
summary:
  This document provides guidance for the writing style in the
  Velociraptor documentation. It specifies some informal standards
  and advice with the goal of ensuring as much consistency as possible
  in our prose content.
description:
  This document provides guidance for the writing style in the
  Velociraptor documentation. It specifies some informal standards
  and advice with the goal of ensuring as much consistency as possible
  in our prose content.
---

This document provides guidance for the writing style in the
Velociraptor documentation. It specifies some informal standards and
advice with the goal of ensuring as much consistency as possible in
our prose content irrespective of author.

The guidance in this document is intended to:
- allow newcomers to quickly familiarize themselves with the writing
  style rules that have been used in the existing content on the
  documentation website.
- centralize style-related decisions for written content.

The advice is intended to be helpful and should not be seen as
a hurdle to contributions. If your contribution doesn't subscribe to
all the guidelines that's perfectly OK - we can fix it up to be more
compliant during future reviews.

This document is also a work-in-progress, and not set-in-stone
"rules".

## Markdown flavor

Our docs website is compiled by Hugo which interprets markdown based
on the Commonmark standard. Therefore it's best to avoid using
features from any other flavors of markdown such as GFM, as they may
not be rendered correctly or at all by Hugo.

## Text wrapping

Hard wrap paragraph text at 70 or 80 characters. This makes it easier
to review GitHub pull requests, which display changes side-by-side in
two columns.

Your code editor may provide an auto-wrap option or an extension that
makes this easy. For example, in VSCode you can use
[Rewrap](https://marketplace.visualstudio.com/items?itemName=stkb.rewrap).

Exceptions to hard-wrapping are:
- [long links](#internal-links) (internal or external) where it is
  preferable to have the link on its own line and NOT wrap it.
- markdown tables.

## HTML content

Only use inline HTML when markdown cannot provide the same result, and
even so try to avoid inline HTML except when it's absolutely
necessary. Having as much content as possible in markdown form
simplifies website style changes, as well as automated style checking
and content updates.

When writing content in HTML the same style rules apply as described
in the Markdown flavor section.

### Inline code

Avoid overusing `inline code` or the prose starts to look like
patchwork.

Use `inline code` only for:

- file paths, file names
- CLI commands, keywords, flags
- terms that the user will type
- VQL keywords, variable names and snippets
- Artifact names, artifact parameter/key names and values, field names
  and values

Do not use it for:

- brand names
- defining new terms (use bold text instead)
- names of GUI controls, controls and menu options (use bold text
  instead)

For the last 2 cases above it is recommended to use bold text for
emphasis the first time a term is used. When doing so it is not
necessary to use quotes around the term.

### Bold and italic

Use double asterisks for bold (`**bold**`) and single underscores for
italic (`_italic_`). Do not use single asterisks for italic.
Underscores are the convention used by most of the existing
documentation.

### Block code

We currently support `browser`, `python`, `yaml`, `sql`, `json`,
`bash`, `powershell`, `vql`, `text`, `shell` syntax highlighting via
Hugo's built-in Chroma highlighter (the `vql` tag is aliased to the
`sql` lexer since VQL is SQL-derived).

Prefer the `vql` syntax highlighting tag for VQL code blocks over `sql`,
although they are similar.

###### Example

``````text
```vql
SELECT read_file(path="C:/Windows/notepad.exe", accessor="file")
FROM scope()
```
``````

produces this syntax-highlighted code block

```vql
SELECT read_file(path="C:/Windows/notepad.exe", accessor="file")
FROM scope()
```


### Admonitions (notices)

Try not to overuse admonition blocks. In particular, try to avoid
having two or more of them adjacent, especially if they are the same
admonition type.

Try to use them sparingly when the reader's attention needs to be
drawn to something specific. Often the content in an admonition block
can be rewritten as part of the normal text content, and therefore
doesn't need to be wrapped in its own block.

Admonitions use the GitHub-style blockquote syntax:

```md
> [!NOTE]
> Content of the admonition.
```

We support 5 admonition types:

> [!NOTE]
> A **note** provides supplementary information that is useful but
> not essential to the surrounding text.

> [!TIP]
> A **tip** is a suggestion that helps the reader, such as a shortcut
> or an alternative way of doing something.

> [!IMPORTANT]
> An **important** admonition highlights information that is critical
> to the reader, such as a requirement that must be met.

> [!WARNING]
> A **warning** alerts the reader to a potential problem that should
> be avoided.

> [!CAUTION]
> A **caution** is stronger than a warning: it indicates a risk of
> serious damage or loss.

Admonition titles are optional but recommended. A title is written
after the type marker:

```md
> [!WARNING] My custom title
> Content of the admonition.
```

### Unordered lists

Use `-` not `*`. Just for consistency.

### Shell commands

The privilege indicator (e.g. `#` or `$`) depends on future styling
decisions and is TBD.

Use generic file names and omit version numbers and architecture where
possible.

Use platform-appropriate command alternatives where applicable.

When providing command examples, use a consistent order for the command
components: `[binary]` `[command]` `[subcommand]` `[flags]` `[args]`.

### Internal links

Use markdown links rather than Hugo `ref` or `relref` shortcodes.

Avoid splitting links across lines. Even though this is valid it makes
future link maintenance more complicated. If a link is long:
- start it on a new line, and
- don't hard wrap it.

Hugo will do internal link checking automatically. So always check
your Hugo output for issues before submitting a PR.

When internal links are invalid, Hugo will fail to compile and refuse
to start, but this only happens on dev server start, so do also
remember to check the console output.

The same no-line-break rule applies to external links too: avoid
splitting any link text or URL across lines.

## Common page structures

### Ordinary documentation pages

#### Page metadata

Always try to add a meaningful `summary` field to the page metadata.
When using the `children` shortcode, it defaults to creating a summary
if one is not defined, and it does this by grabbing the first few
paragraphs/sentences from the page which is often not ideal. Usually
this "auto-summary" is not very helpful so it's better to carefully
craft one rather than relying on "auto-summary" feature.


### KB articles

Tags are recommended on KB articles. These help users find related
content.

Do not use meaningless tags such as "velociraptor" or "DFIR".

Avoid using tags that are terms which already appear in the page
content, because those can just be found with regular index-based
searches. A tag should ideally be an association with some broader
concept that is not explicitly mentioned in the content itself.

### VQL reference documents (i.e. `vql.yaml`)

Top level section headings should be level-3/H3 (`###`). The reason
for this is that when presented on the website, H1 is already used for
the page title, and H2 is used for the name of each
function/plugin/accessor. So headings within the section for each
function/plugin/accessor need to be H3 or lower.

- Description (heading is autogenerated)
  - Lead
  - Body
- Example (or Examples)
  - one or more examples
- Notes
  - notes or cautions about common considerations or pitfalls
- See also
  - links to other functions that are likely to be related or of
    interest

### Examples

Examples should _always_ use Level-6 headings, regardless of their
position in the heading hierarchy. This ensures a consistent style for
all examples and allows Hugo to create a hyperlink for each example,
which is important for sharing on community support on forums like
Discord.

For example:

```md
###### Example
```

L6 headings also won't appear in TOCs, so this also prevents that from
accidentally happening.

Don't use a colon after the word Example _unless_ there's a subsequent
example title such as "Example: Recursive use case".


### UI Elements

Bold all UI elements (buttons, tabs, menu names) to help users scan
the page quickly.

#### Button icons

When you refer to a GUI button that has an icon, include the same
FontAwesome icon inline so the reader can match the text to what they
see on screen. Write the button name in bold, then the icon in
parentheses:

```md
Select the **Add user** (<i class="fa-solid fa-plus"></i>) button.
```

Use the icon that the GUI actually uses, not a lookalike. The GUI
renders icons with `<FontAwesomeIcon icon="..."/>` in
`gui/velociraptor/src/components/`; the `icon` value maps to the
`fa-solid fa-<name>` class (for example, `plus` becomes
`fa-solid fa-plus`). Check the relevant component before adding an
icon to a page.

This is one of the few cases where inline HTML is the right choice
(see [HTML content](#html-content)); there is no markdown equivalent
for an icon. Some older pages still use the legacy `fas` prefix (for
example, `<i class="fas fa-plus"></i>`), but prefer the `fa-solid`
form for new content.

> [!NOTE]
> Don't confuse this with the built-in `icon` shortcode, which renders
> Hextra's SVG icon set (such as the checkmarks in tables). GUI button
> icons come from FontAwesome and use the inline `<i>` form above.


### CLI command reference pages

Pages under `docs/cli/commands/` document individual CLI commands
and command groups. They follow a consistent heading structure:

#### Command/subcommand headings

Each command or subcommand gets a Level-3 heading:

```md
### [ artifacts list ]

### [ config show ]

### [ fuse container ]
```

The reason for using square brackets is that inline code notation
overrides heading formatting and looks ugly. So this is just an
alternative way to indicate that the commands are literals without
using inline code notation.

After the `###` command heading, include a text code block
showing the usage syntax (flags, arguments, defaults). This block
should be taken from the command's `-h` output, but omit the flags
that the `-h` flag displays which are common to all commands.

``````text
artifacts list [<flags>] [<regex>]
    Print all artifacts

    -d, --[no-]details ...  Show more details (Use -d -dd for even more)

Args:
  [<regex>]  Regex of names to match.
``````

#### Separators

On pages documenting multiple subcommands, separate each
subcommand section with a horizontal rule (`---`).

#### Sub-sections within a command

Use `####` (Level-4) headings for major topics within a
command's documentation.

Use `#####` (Level-5) headings for auxiliary content such as
notes and see-also sections.

Use `######` (Level-6) headings for examples (see the
[examples](#examples) section above).

> [!NOTE]
> The heading hierarchy for CLI command pages is:
>
> - `### [ command.subcommand ]` — command signature
> - `####` — major topic within the command
> - `#####` — notes, see-also, usage notes
> - `######` — examples

#### Cross-references to other commands

When linking to another CLI command from within a command page,
use the `[[ command ]]` convention in the link text. This pairs
the bracket-notation style of the heading with a standard markdown
link:

```md
- [[ fuse container ]](/docs/cli/commands/fuse/),
  which allows you to mount collection containers instead of
  extracting them.

- [[ decrypt ]](#-decrypt-), which removes the encryption from
  collection containers.
```

This convention signals to the reader that the link refers to
another CLI command (identifiable by the bracket style), even
when skimming the page. This is again just an alternative to using
inline code notation that makes things a bit more clear to the reader.
