# Generic.Detection.GitConfigExecution

Finds Git repositories whose own configuration makes Git run a program,
and flags those where the program is stored inside the repository itself.

Git reads `.git/config` and `.git/info/attributes` from the repository on
disk. These files are never transferred by `git clone`, but a repository
delivered as an archive (zip, tarball) or through another version control
system (e.g. Fossil, which treats `.git` as an ordinary folder) carries them
as plain files. An attacker can then ship:

```
# .git/info/attributes
* filter=ltr
# .git/config
[filter "ltr"]
    clean = .git/ltr
```

where `.git/ltr` is a shell script. Every Git command that reads the
working tree (`git status`, `git diff`, `git add`, editors and shell prompts
that run `git status` in the background) then executes it. No hook is
involved. This was used in fake job-interview repositories attributed to
DPRK operators (WaterPlum / Contagious Interview, OtterCandy stealer).

The artifact reports every configuration entry that names a program:
`filter.<name>.clean|smudge|process`, `core.fsmonitor`, `core.hooksPath`,
`core.sshCommand`, `core.pager`, `core.editor`, `core.askPass`,
`core.gitProxy`, `sequence.editor`, `gpg.program`, `credential.helper`,
`diff.<name>.textconv|command` and `merge.<name>.driver`.

`PointsInsideRepo` is true when the program is a path relative to the
repository (e.g. `.git/ltr`, `.githooks`, `./tools/x`) or an absolute path
inside it; plain command names found on `PATH` (e.g. `git-lfs`) are not.

Severity:
- `HIGH`: a filter or `core.fsmonitor` command inside the repository;
  for a filter, also assigned to files by `.git/info/attributes` or by
  `.gitattributes` in the working tree. This is the lure described above.
- `MEDIUM`: any other entry that points inside the repository (e.g. a
  repository-relative `core.hooksPath`), or a filter inside the repository
  that no attributes file assigns yet.
- `LOW`: entries that run a program from `PATH` or elsewhere (Git LFS,
  diff drivers, credential helpers), and a `core.hooksPath` that names the
  default `.git/hooks`. Usually legitimate; hidden unless `ShowAll` is set.

The search skips directories that are expensive and never hold
repositories of interest (`node_modules`, caches, Git object stores).
The section parser does not handle a `[` inside a value.


---

````yaml
name: Generic.Detection.GitConfigExecution
author: "Martin Monperrus"
description: |
  Finds Git repositories whose own configuration makes Git run a program,
  and flags those where the program is stored inside the repository itself.

  Git reads `.git/config` and `.git/info/attributes` from the repository on
  disk. These files are never transferred by `git clone`, but a repository
  delivered as an archive (zip, tarball) or through another version control
  system (e.g. Fossil, which treats `.git` as an ordinary folder) carries them
  as plain files. An attacker can then ship:

  ```
  # .git/info/attributes
  * filter=ltr
  # .git/config
  [filter "ltr"]
      clean = .git/ltr
  ```

  where `.git/ltr` is a shell script. Every Git command that reads the
  working tree (`git status`, `git diff`, `git add`, editors and shell prompts
  that run `git status` in the background) then executes it. No hook is
  involved. This was used in fake job-interview repositories attributed to
  DPRK operators (WaterPlum / Contagious Interview, OtterCandy stealer).

  The artifact reports every configuration entry that names a program:
  `filter.<name>.clean|smudge|process`, `core.fsmonitor`, `core.hooksPath`,
  `core.sshCommand`, `core.pager`, `core.editor`, `core.askPass`,
  `core.gitProxy`, `sequence.editor`, `gpg.program`, `credential.helper`,
  `diff.<name>.textconv|command` and `merge.<name>.driver`.

  `PointsInsideRepo` is true when the program is a path relative to the
  repository (e.g. `.git/ltr`, `.githooks`, `./tools/x`) or an absolute path
  inside it; plain command names found on `PATH` (e.g. `git-lfs`) are not.

  Severity:
  - `HIGH`: a filter or `core.fsmonitor` command inside the repository;
    for a filter, also assigned to files by `.git/info/attributes` or by
    `.gitattributes` in the working tree. This is the lure described above.
  - `MEDIUM`: any other entry that points inside the repository (e.g. a
    repository-relative `core.hooksPath`), or a filter inside the repository
    that no attributes file assigns yet.
  - `LOW`: entries that run a program from `PATH` or elsewhere (Git LFS,
    diff drivers, credential helpers), and a `core.hooksPath` that names the
    default `.git/hooks`. Usually legitimate; hidden unless `ShowAll` is set.

  The search skips directories that are expensive and never hold
  repositories of interest (`node_modules`, caches, Git object stores).
  The section parser does not handle a `[` inside a value.

reference:
  - https://jp.security.ntt/insights_resources/tech_blog/waterplum_git_clean_en
  - https://github.com/git/git/blob/master/Documentation/gitsecurityboundary.adoc
  - https://git-scm.com/docs/gitattributes#_filter

type: CLIENT

parameters:
  - name: SearchRoots
    description: |
      Glob(s) of directories to search for repositories, one per line.
      Empty means the user home directories of the client's OS.
    default: ""
  - name: MaxDepth
    description: Maximum directory depth below each search root.
    type: int
    default: 6
  - name: ExcludeDirRegex
    description: Directories matching this regex are not descended into.
    type: regex
    default: '[/\\](node_modules|\.ecryptfs|\.cache|\.npm|\.cargo|\.rustup|\.m2|\.gradle|\.venv|venv|site-packages|__pycache__|\.mozilla|\.thunderbird|[Cc]ache|Cache_Data|Code Cache|GPUCache|Service Worker|IndexedDB|\.local[/\\]share[/\\](docker|containers|Trash)|snap|Library[/\\](Caches|Containers|Group Containers|Application Support[/\\](Google|BraveSoftware|Firefox))|AppData[/\\](Local[/\\](Temp|Packages|Google|Microsoft|BraveSoftware|Mozilla)|Roaming[/\\]Mozilla)|\.git[/\\](objects|refs|logs|lfs|hooks|worktrees))$'
  - name: ShowAll
    description: Also report LOW severity entries.
    type: bool
  - name: UploadArmedFiles
    description: Upload the config, attributes and in-repository program of HIGH findings.
    type: bool
  - name: YaraRule
    description: |
      Also scanned against every config file; the result is in YaraHits.
      Matches a filter command that lives inside `.git`.
    type: yara
    default: |
      rule Git_Config_Filter_Running_Script_From_Dot_Git
      {
          strings:
              $filter = /\[filter[ \t]+"[^"\r\n]{1,40}"\]/
              $cmd = /(clean|smudge|process)[ \t]*=[ \t]*\.git[\/\\]/
          condition:
              filesize < 64KB and $filter and $cmd
      }

sources:
  - query: |
      LET HostOS <= SELECT OS FROM info()

      LET DefaultRoots <= if(condition=HostOS[0].OS =~ "windows",
          then=("C:/Users/*",),
          else=if(condition=HostOS[0].OS =~ "darwin",
                  then=("/Users/*", "/var/root"),
                  else=("/home/*", "/root")))

      LET Roots <= if(condition=SearchRoots,
          then=filter(list=split(string=SearchRoots, sep="\\s*\\n\\s*"), regex="."),
          else=DefaultRoots)

      LET Globs <= SELECT * FROM chain(
          a={ SELECT _value + "/**" + str(str=MaxDepth) + "/.git/config" AS G
              FROM foreach(row=Roots) },
          b={ SELECT _value + "/**" + str(str=MaxDepth) + "/.git/modules/**3/config" AS G
              FROM foreach(row=Roots) })

      LET Configs = SELECT OSPath, OSPath.Dirname AS GitDir,
          if(condition=OSPath.Dirname.Basename = ".git",
             then=OSPath.Dirname.Dirname,
             else=OSPath.Dirname) AS RepoDir
        FROM glob(globs=Globs.G, nosymlink=TRUE,
                  recursion_callback="x => NOT x.OSPath =~ ExcludeDirRegex")
        WHERE NOT IsDir

      LET Escape(S) = regex_replace(source=S, re='''([\\.+*?()|\[\]{}^$])''', replace='''\${1}''')

      -- One row per [section] of the config file.
      LET Sections(Path) = SELECT lowcase(string=Name) AS Name,
            Sub, Body
        FROM parse_records_with_regex(file=Path,
            regex='''(?ms)^\s*\[\s*(?P<Name>[A-Za-z0-9.-]+)(?:\s+"(?P<Sub>[^"]*)")?\s*\](?P<Body>[^\[]*)''')

      -- One row per key = value line of a section body.
      LET Entries(Path) = SELECT * FROM foreach(row=Sections(Path=Path), query={
          SELECT Name AS Section, Sub AS Subsection,
                 lowcase(string=Key) AS Key, Value
          FROM parse_records_with_regex(file=Body, accessor="data",
              regex='''(?m)^[ \t]*(?P<Key>[A-Za-z][A-Za-z0-9-]*)[ \t]*=[ \t]*(?P<Value>[^\r\n]*?)[ \t]*$''')
      })

      LET Executing(Path) = SELECT *,
            if(condition=Subsection,
               then=format(format="%v.%v.%v", args=[Section, Subsection, Key]),
               else=format(format="%v.%v", args=[Section, Key])) AS Setting,
            regex_replace(source=regex_replace(source=Value, re='''^["']|["']$''', replace=""),
                          re='''^!\s*''', replace="") AS Command
        FROM Entries(Path=Path)
        WHERE (Section = "filter" AND Key =~ "^(clean|smudge|process)$")
           OR (Section = "core" AND Key =~ "^(fsmonitor|hookspath|sshcommand|pager|editor|askpass|gitproxy)$"
               AND NOT Value =~ "^(true|false|yes|no|on|off|0|1)?$")
           OR (Section = "sequence" AND Key = "editor")
           OR (Section = "gpg" AND Key = "program")
           OR (Section = "credential" AND Key = "helper")
           OR (Section = "diff" AND Key =~ "^(textconv|command)$")
           OR (Section = "merge" AND Key = "driver")

      -- Lines of the attributes files that assign a filter.
      LET Assigned(RepoDir, GitDir) = SELECT Line FROM foreach(
          row=(GitDir + "/info/attributes", RepoDir + "/.gitattributes"),
          query={
            SELECT str(str=_value) + ": " + Line AS Line
            FROM parse_lines(filename=_value)
            WHERE Line =~ "filter="
          })

      LET Rows = SELECT * FROM foreach(row=Configs, query={
          SELECT RepoDir, OSPath AS ConfigPath, Setting, Value,
                 Command =~ '''^\.{1,2}[/\\]|^\.git[/\\]|^\.[A-Za-z0-9_-]+([/\\\s]|$)|^[A-Za-z0-9_.-]+[/\\]'''
                   OR Command =~ ("^" + Escape(S=str(str=RepoDir)))
                   AS PointsInsideRepo,
                 Setting = "core.hookspath"
                   AND Command =~ ("^(\\.git[/\\\\]hooks|" + Escape(S=str(str=GitDir)) + "[/\\\\]hooks)[/\\\\]?$")
                   AS DefaultHooks,
                 Section, Subsection,
                 if(condition=Section = "filter",
                    then=filter(list=Assigned(RepoDir=RepoDir, GitDir=GitDir).Line,
                                regex="filter=" + Subsection + "(\\s|$)"),
                    else=[]) AS AssignedBy,
                 GitDir
          FROM Executing(Path=OSPath)
      })

      LET Scored = SELECT RepoDir, ConfigPath, Setting, Value, PointsInsideRepo, AssignedBy,
          if(condition=DefaultHooks, then="LOW", else=if(condition=PointsInsideRepo AND ((Section = "filter" AND AssignedBy)
                                             OR Setting = "core.fsmonitor"),
             then="HIGH",
             else=if(condition=PointsInsideRepo, then="MEDIUM", else="LOW"))) AS Severity,
          GitDir
        FROM Rows

      SELECT RepoDir, Severity, Setting, Value, PointsInsideRepo, AssignedBy, ConfigPath,
          { SELECT Rule FROM yara(rules=YaraRule, files=ConfigPath) } AS YaraHits,
          if(condition=UploadArmedFiles AND Severity = "HIGH",
             then={ SELECT * FROM chain(
                      a={ SELECT upload(file=ConfigPath) AS Upload FROM scope() },
                      b={ SELECT upload(file=GitDir + "/info/attributes") AS Upload FROM scope() },
                      c={ SELECT upload(file=RepoDir + "/" + regex_replace(source=Value, re='''^["'!]+|["']$|\s.*$''', replace="")) AS Upload FROM scope() }) }) AS Uploads
      FROM Scored
      WHERE ShowAll OR Severity != "LOW"
````



