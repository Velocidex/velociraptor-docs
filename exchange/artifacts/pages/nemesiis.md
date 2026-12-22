# Windows.Detection.NemesIIS

Detection for the December 2026 IIS vulnerabilities:

- NemesIIS (CVE-2026-142748): code injection in classic ASP.NET on .NET
  Framework via the request path (unauthenticated RCE as the app pool
  identity).
- IIS2Bleed (CVE-2026-145705): HTTP.sys multipart range over-read over
  HTTP/2 and HTTP/3 that can leak web.config and its machineKey.
- CVE-2026-105519: IIS path equivalence flaw that bypasses ASP.NET Forms
  authentication access restrictions (see AuthBypassLogs).

Runs only on hosts with IIS (applicationHost.config present).

Compromise levels (CompromiseLevel notebook cell, added to every hunt and
flow notebook; Recalculate it once clients have finished):

| Level | Stage | Evidence |
|---|---|---|
| 1 | Attempted | Exploit requests in IIS logs only |
| 2 | Reached compiler | Payload compiled (CompiledPages, CodeGenYara), ASP.NET injected code errors, a request naming a carrier this host has |
| 3 | Code executed | Command output files, USN output traces, w3wp / app pool processes, PowerShell as an app pool, commands or output read back through the exploit (IIS log, 200 / 500 / 888) |
| 4 | Hands-on | Output beyond canned recon or written over 10+ minutes, tooling, folder probing, app pool -> SYSTEM, app pool PowerShell with download / key / encoded content, machine key theft, file write, download or in-memory load through the exploit (IIS log, 200 / 500 / 888) |
| 5 | Active or persistent | Webshell on disk, new unsigned IIS module, persistence, live w3wp descendants or High live processes, C2 connections |

- Canned recon (a PID, `whoami`, `hostname`, `systeminfo`, `set /a`) is what
  scanners and PoCs run automatically: it proves code ran, not that an
  operator was involved.
- Patch and reboot time is a hard boundary: exploit requests after it
  cannot succeed. Only a webshell, a stolen machineKey (forged ViewState
  still works after patching) or other persistence matters after it.
- To decide whether a host is still active: follow the attacker IPs
  (notebook suggestion "NemesIIS attacker IPs per host" collects
  Generic.Detection.Logs for their non-exploit requests), look for web
  files created since the first execution, and check live processes,
  connections, persistence and key / credential rotation.

Sources:

- NemesIISLogs: exploit requests in IIS / HTTPERR logs, one row per
  distinct line, ordered by EventTime. Identical lines from log copies
  collapse into one row: Seen counts them and LogFiles lists the files.
  Actions says what the injected code does (PayloadRules: VulnCheck,
  Recon, KeyTheft, CommandExec, OutputReadback, FileWrite, Download,
  InMemoryLoad, Reflection, Persistence, InputFromRequest; empty = a
  plain check) and
  Payload is the constructor body made readable. The notebook suggestion
  "NemesIIS exploitation story per host" turns these rows into a per host,
  per attacker timeline of stages.
  HTTP status is not a reliable success indicator (888 means a scanner's
  injected code ran). The Indicators column
  names the patterns that matched the line:
  BreakoutPrefix (path starts `/:<U+201D>,1)`), VBConstructor
  (`Shared Sub New ... HttpContext.Current.Response`), GuardRepair
  (`Sub R(__ctrl) #Const P=1 #EndIf`), WinSxSCarrier (traversal to the
  aspnet_webadmin default.aspx), PoCMarker (NEMESIIS / __NEM_),
  LoaderReadback (GET of o_xxxxxx.txt), EncodedQuote (%u0022, %u201C/D,
  %E2%80%9C, U+2028 and similar in the request), `Cookieless` (`/(X(A))/`),
  LongPath (stem >= 250 chars, only with IncludeLowFidelity),
  VBDirective (`#If` / `#Const` / `#ExternalSource` in the request, High
  tier), KnownSourceIP (SourceIPRegex, Medium), Padding (long `\..` runs
  or `ssss` filler, Low) and QuestionInPath (a literal `?` in the logged
  path, Low, only with IncludeLowFidelity).
  Confidence: High = any of the first five or VBDirective, except a WinSxSCarrier
  request that got a 404 / 400 and names a carrier folder this host does
  not have (a failed attempt: Medium). CarrierOnHost shows whether the
  requested carrier exists here. Medium = LoaderReadback or EncodedQuote,
  Low = `Cookieless` / `LongPath` only.
  CarrierFolder is the WinSxS folder name the request guessed: scanners
  cycle through names and only the one matching this host (see the
  exposure artifact Carrier source) reaches the compiler. Not404 flags
  requests that did not return 404: review those first.
  Fields come from each log's #Fields header (W3CFieldGroups), so extra
  logged fields are handled: ScBytes (response size, e.g. how much output or
  key material was returned), CsBytes, TimeTaken (ms, compile time for a
  payload that reached the compiler) and XForwardedFor (client IP behind a
  proxy). W3CFieldRegex / HttpErrFieldRegex are only the fallback.
  HTTPERR lines are parsed with HttpErrFieldRegex and HttpErrReason holds
  the HTTP.sys reason. HTTP.sys rejected those requests (e.g. URL,
  BadRequest) before ASP.NET, so they are at most Medium unless the
  reason shows the request reached the application pool
  (HttpErrReachedAppRegex).
- IIS2BleedLogs: per log file and client IP, 8.3 short name requests
  (e.g. WEB~1.CON) and 206 responses. Short name + 206 from one client is
  the pattern to review. The over-read itself is not logged.
- CodeGenYara: YARA over Temporary ASP.NET Files for injected VB source
  and compiled assemblies. A hit means the injected code was compiled.
- CompiledPages: ASP.NET .compiled records from Temporary ASP.NET Files
  (and any custom tempDirectory). CompileTime is when the page was first
  compiled, VirtualPath is the request path that was compiled, and the
  matching App_Web assembly timestamps are added. NemesIISPayload (High)
  means the compiled path or its dependencies hold a NemesIIS payload or
  the WinSxS carrier: that request reached the compiler. SourceMissing
  (Medium) is a page compiled after DateAfter whose source file is gone,
  for example a web shell deleted after use. CompiledAfterDate (Low) is a timeline row:
  the December .NET update can cause many legitimate recompiles.
- WebShells: YARA sweep of server side scripts and configs in every IIS
  site root and `\inetpub` on every fixed drive (not date limited, so
  files with altered timestamps are still scanned) and reported web shell names
  (High / Medium). Also lists scripts, bin DLLs and App_Code sources
  created or modified after DateAfter (RecentFileRegex). Configs are not
  listed on date alone: installers and admins change them, and a config
  that carries code is caught by YARA. DLLs with a trusted Authenticode
  signature (Microsoft products, vendor and NuGet libraries) are skipped
  unless IncludeSignedDlls. Site code is normally unsigned, so an
  unsigned DLL is only Medium when it runs at application start or
  registers an HTTP module itself (BinDllYara), which needs no config
  change. ModifiedInPlace = created before DateAfter, modified after
  (updates, or code added to an existing file). Files changed together (BulkChangeCount within
  BulkChangeWindowSec, e.g. a deployment) collapse into one BulkChange
  row. Detections include NTFS $SI times and are uploaded. For $SI vs $FN
  comparison collect Windows.NTFS.MFT for the same paths.
- TempFiles: command output (o_xxxxxx.txt, `%TEMP%\o` and `%TEMP%\e` with no
  extension, nmx_ / nem_ files), zz_probe.txt, KB*.tmp and dropped tooling
  in Windows\Temp and the profile TEMP folders app pools write to. Head
  holds the first 4 KB; MarkerInContent flags NEMESIIS end markers or IOCs.
  An `o` / `e` file with no extension is High when both exist (OEPair) or the content is
  base64 or PowerShell CLIXML output (EncodedOrPsOutput). Also reported:
  `nms*.txt` recon output, `nemesis_part_*.txt` key loot,
  `nemesis_collect.ps1` and `p.ps1` loaders, `ps_*.dat` (PsRun), EDR
  killer status logs, `Chrome-*.exe` miners and `.sys` drivers (Medium).
- ProcessEvents: Sysmon 1 / Security 4688 (ProcessEventLogs). Reports:
  any child of w3wp.exe; any process running as an app pool account at any
  depth (IIS APPPOOL\* or S-1-5-82-*, and custom processModel accounts:
  descendants inherit the account, so `w3wp > cmd > whoami` is covered
  without walking the tree); an IOC in the command line or the parent's
  command line (ties a grandchild to the `cmd /c ... > %TEMP%\o` loader
  that the exploit runs); an app pool account starting a SYSTEM process (any potato,
  renamed or not); a w3wp child or app pool process running from
  DropPathRegex (High, e.g. a side-loaded signed EXE in ProgramData); and
  compiler command lines with injection characters.
  PrecedingCompile is the last w3wp `vbc` / `csc` start within
  CompileWindowSec: a process right after a compile is High. Normal helpers
  (BenignChildRegex) are skipped but their children are not. `w3wp -> vbc`
  is kept as Low. Security 4663 carrier reads (needs SACLs). Exchange app
  pools run as SYSTEM, so for Exchange only direct children and IOC
  matches apply.
- LiveProcesses: running processes up to four levels below w3wp.exe,
  processes running as an app pool account, app pool -> SYSTEM children,
  IOC command lines (own or parent) and reported tools in Windows\Temp,
  with the parent's name, command line and user. One running from
  DropPathRegex is High.
- Network: live connections to reported C2 addresses.
- PowerShellEvents: Windows PowerShell 400 (full command line, on by
  default) and Operational 4104 script blocks (PowerShell 5 and 7).
  -EncodedCommand is decoded and searched too. Matches lists each
  PowerShellRules rule that hit with the text it matched (first match per
  rule), MatchedRules the rule names, and IOCMatch the CommandLineRegex
  text that matched. AppPoolUser = 4104 run as S-1-5-82-*. High = an IOC,
  or an app pool user with a rule hit. Medium = app pool user or a
  MachineKey hit. Low rows need IncludeLowFidelity.
- UsnJournal: USN journal records on every NTFS drive matching UsnPathRegex,
  one row per file, including files already deleted: WritableProbe
  (zz_probe.txt create/delete pairs show which folders were writable),
  CommandOutput (Overwrites on %TEMP%\o roughly counts commands),
  ReportedWebShellName, Tooling, WebScriptChange in web roots and CodeGen
  (.vb / compiler files). The $J often only covers hours to weeks.
- AspNetErrors: ASP.NET 1309 / 1310 events with NemesIIS traces in the
  exception (WinSxS carrier, \...\ traversal or "leading .. to exit above
  the top directory", injected VB, proof-of-concept markers, encoded quotes). Encoded
  quotes in the request followed by these errors are a strong signal.
  IncludeAllAspNetErrors returns every 1309 / 1310.
- AccountsAndPersistence: account creation and group membership changes
  (4720/4728/4732/4756), scheduled tasks (4698) and services (7045) after
  DateAfter, plus local accounts matching AccountNameRegex (`svc_iis*`, `nmsadm`; task
  names such as `NmsRna*` match too).
  Kept when the account matches AccountNameRegex, the subject is an app
  pool, the task command / service image path matches CommandLineRegex or
  PersistenceRegex, or an account was created or added to a group.
  Routine activity (LAPS password changes, MDM, GPO and Office tasks,
  backup and vendor services) is dropped unless IncludeAllPersistence.
  Repeated registrations collapse to one row with FirstSeen, LastSeen
  and Count.
- IISModules: how IIS implants persist. Native modules (globalModules),
  ISAPI filters and ISAPI extension handlers in applicationHost.config,
  and managed modules / handlers in applicationHost.config and site /
  framework web.config files. Native DLLs are checked with Authenticode
  (IIS, Microsoft product and vendor modules are signed). High = unsigned
  or untrusted DLL created or modified after DateAfter or in a writable
  folder; Medium = any other unsigned DLL, or a new DLL from a
  non-Microsoft signer. Managed types outside DefaultManagedTypeRegex are
  Medium when the registering config changed after DateAfter (find the
  assembly in the site bin folder). IncludeAllModules lists everything.
- Crashes: bug check 0x3B / 0x12E (IIS2Bleed can crash HTTP.sys). Other
  bug checks, unexpected shutdowns and dump files need IncludeLowFidelity.
- AuthBypassLogs: CVE-2026-105519 (IIS path equivalence access bypass)
  heuristic. Reads deny rules (users="?" or "*") from every web.config in
  each IIS application, then lists successful (200) requests with no
  logged user to those paths, per client and URI. OddPath (Medium) marks
  URIs with path equivalence style anomalies. No public exploit indicators
  exist yet, so review these rather than treat them as detections. If IIS
  does not log Forms authenticated users in cs-username, legitimate page
  views also appear: compare against known users' client IPs.
- ViewStateEvents: ASP.NET event 1316. A forged ViewState with the correct
  leaked key does NOT log this.

Notes:

- Default timeout is 30 minutes (resources timeout 1800). Large IIS log
  sets, USN journals and web roots can exceed Velociraptor's 10 minute
  default.
- IIS logs are discovered on all drives: applicationHost.config, the
  HTTP.sys ErrorLoggingDir registry value and a search of fixed drives.
- Log fields come from each file's #Fields header, so custom W3C field sets parse correctly.
- `w3wp.exe -> vbc.exe` alone is normal dynamic compilation (Low).
- YARA rules: Huntress gist rules, the Nextron signature-base temp file
  rule by Florian Roth and X__Junior (DRL 1.1), and local additions.


---

````yaml
name: Windows.Detection.NemesIIS
author: Matt Green - @mgreen27
description: |
  Detection for the December 2026 IIS vulnerabilities:

  - NemesIIS (CVE-2026-142748): code injection in classic ASP.NET on .NET
    Framework via the request path (unauthenticated RCE as the app pool
    identity).
  - IIS2Bleed (CVE-2026-145705): HTTP.sys multipart range over-read over
    HTTP/2 and HTTP/3 that can leak web.config and its machineKey.
  - CVE-2026-105519: IIS path equivalence flaw that bypasses ASP.NET Forms
    authentication access restrictions (see AuthBypassLogs).

  Runs only on hosts with IIS (applicationHost.config present).

  Compromise levels (CompromiseLevel notebook cell, added to every hunt and
  flow notebook; Recalculate it once clients have finished):

  | Level | Stage | Evidence |
  |---|---|---|
  | 1 | Attempted | Exploit requests in IIS logs only |
  | 2 | Reached compiler | Payload compiled (CompiledPages, CodeGenYara), ASP.NET injected code errors, a request naming a carrier this host has |
  | 3 | Code executed | Command output files, USN output traces, w3wp / app pool processes, PowerShell as an app pool, commands or output read back through the exploit (IIS log, 200 / 500 / 888) |
  | 4 | Hands-on | Output beyond canned recon or written over 10+ minutes, tooling, folder probing, app pool -> SYSTEM, app pool PowerShell with download / key / encoded content, machine key theft, file write, download or in-memory load through the exploit (IIS log, 200 / 500 / 888) |
  | 5 | Active or persistent | Webshell on disk, new unsigned IIS module, persistence, live w3wp descendants or High live processes, C2 connections |

  - Canned recon (a PID, `whoami`, `hostname`, `systeminfo`, `set /a`) is what
    scanners and PoCs run automatically: it proves code ran, not that an
    operator was involved.
  - Patch and reboot time is a hard boundary: exploit requests after it
    cannot succeed. Only a webshell, a stolen machineKey (forged ViewState
    still works after patching) or other persistence matters after it.
  - To decide whether a host is still active: follow the attacker IPs
    (notebook suggestion "NemesIIS attacker IPs per host" collects
    Generic.Detection.Logs for their non-exploit requests), look for web
    files created since the first execution, and check live processes,
    connections, persistence and key / credential rotation.

  Sources:

  - NemesIISLogs: exploit requests in IIS / HTTPERR logs, one row per
    distinct line, ordered by EventTime. Identical lines from log copies
    collapse into one row: Seen counts them and LogFiles lists the files.
    Actions says what the injected code does (PayloadRules: VulnCheck,
    Recon, KeyTheft, CommandExec, OutputReadback, FileWrite, Download,
    InMemoryLoad, Reflection, Persistence, InputFromRequest; empty = a
    plain check) and
    Payload is the constructor body made readable. The notebook suggestion
    "NemesIIS exploitation story per host" turns these rows into a per host,
    per attacker timeline of stages.
    HTTP status is not a reliable success indicator (888 means a scanner's
    injected code ran). The Indicators column
    names the patterns that matched the line:
    BreakoutPrefix (path starts `/:<U+201D>,1)`), VBConstructor
    (`Shared Sub New ... HttpContext.Current.Response`), GuardRepair
    (`Sub R(__ctrl) #Const P=1 #EndIf`), WinSxSCarrier (traversal to the
    aspnet_webadmin default.aspx), PoCMarker (NEMESIIS / __NEM_),
    LoaderReadback (GET of o_xxxxxx.txt), EncodedQuote (%u0022, %u201C/D,
    %E2%80%9C, U+2028 and similar in the request), `Cookieless` (`/(X(A))/`),
    LongPath (stem >= 250 chars, only with IncludeLowFidelity),
    VBDirective (`#If` / `#Const` / `#ExternalSource` in the request, High
    tier), KnownSourceIP (SourceIPRegex, Medium), Padding (long `\..` runs
    or `ssss` filler, Low) and QuestionInPath (a literal `?` in the logged
    path, Low, only with IncludeLowFidelity).
    Confidence: High = any of the first five or VBDirective, except a WinSxSCarrier
    request that got a 404 / 400 and names a carrier folder this host does
    not have (a failed attempt: Medium). CarrierOnHost shows whether the
    requested carrier exists here. Medium = LoaderReadback or EncodedQuote,
    Low = `Cookieless` / `LongPath` only.
    CarrierFolder is the WinSxS folder name the request guessed: scanners
    cycle through names and only the one matching this host (see the
    exposure artifact Carrier source) reaches the compiler. Not404 flags
    requests that did not return 404: review those first.
    Fields come from each log's #Fields header (W3CFieldGroups), so extra
    logged fields are handled: ScBytes (response size, e.g. how much output or
    key material was returned), CsBytes, TimeTaken (ms, compile time for a
    payload that reached the compiler) and XForwardedFor (client IP behind a
    proxy). W3CFieldRegex / HttpErrFieldRegex are only the fallback.
    HTTPERR lines are parsed with HttpErrFieldRegex and HttpErrReason holds
    the HTTP.sys reason. HTTP.sys rejected those requests (e.g. URL,
    BadRequest) before ASP.NET, so they are at most Medium unless the
    reason shows the request reached the application pool
    (HttpErrReachedAppRegex).
  - IIS2BleedLogs: per log file and client IP, 8.3 short name requests
    (e.g. WEB~1.CON) and 206 responses. Short name + 206 from one client is
    the pattern to review. The over-read itself is not logged.
  - CodeGenYara: YARA over Temporary ASP.NET Files for injected VB source
    and compiled assemblies. A hit means the injected code was compiled.
  - CompiledPages: ASP.NET .compiled records from Temporary ASP.NET Files
    (and any custom tempDirectory). CompileTime is when the page was first
    compiled, VirtualPath is the request path that was compiled, and the
    matching App_Web assembly timestamps are added. NemesIISPayload (High)
    means the compiled path or its dependencies hold a NemesIIS payload or
    the WinSxS carrier: that request reached the compiler. SourceMissing
    (Medium) is a page compiled after DateAfter whose source file is gone,
    for example a web shell deleted after use. CompiledAfterDate (Low) is a timeline row:
    the December .NET update can cause many legitimate recompiles.
  - WebShells: YARA sweep of server side scripts and configs in every IIS
    site root and `\inetpub` on every fixed drive (not date limited, so
    files with altered timestamps are still scanned) and reported web shell names
    (High / Medium). Also lists scripts, bin DLLs and App_Code sources
    created or modified after DateAfter (RecentFileRegex). Configs are not
    listed on date alone: installers and admins change them, and a config
    that carries code is caught by YARA. DLLs with a trusted Authenticode
    signature (Microsoft products, vendor and NuGet libraries) are skipped
    unless IncludeSignedDlls. Site code is normally unsigned, so an
    unsigned DLL is only Medium when it runs at application start or
    registers an HTTP module itself (BinDllYara), which needs no config
    change. ModifiedInPlace = created before DateAfter, modified after
    (updates, or code added to an existing file). Files changed together (BulkChangeCount within
    BulkChangeWindowSec, e.g. a deployment) collapse into one BulkChange
    row. Detections include NTFS $SI times and are uploaded. For $SI vs $FN
    comparison collect Windows.NTFS.MFT for the same paths.
  - TempFiles: command output (o_xxxxxx.txt, `%TEMP%\o` and `%TEMP%\e` with no
    extension, nmx_ / nem_ files), zz_probe.txt, KB*.tmp and dropped tooling
    in Windows\Temp and the profile TEMP folders app pools write to. Head
    holds the first 4 KB; MarkerInContent flags NEMESIIS end markers or IOCs.
    An `o` / `e` file with no extension is High when both exist (OEPair) or the content is
    base64 or PowerShell CLIXML output (EncodedOrPsOutput). Also reported:
    `nms*.txt` recon output, `nemesis_part_*.txt` key loot,
    `nemesis_collect.ps1` and `p.ps1` loaders, `ps_*.dat` (PsRun), EDR
    killer status logs, `Chrome-*.exe` miners and `.sys` drivers (Medium).
  - ProcessEvents: Sysmon 1 / Security 4688 (ProcessEventLogs). Reports:
    any child of w3wp.exe; any process running as an app pool account at any
    depth (IIS APPPOOL\* or S-1-5-82-*, and custom processModel accounts:
    descendants inherit the account, so `w3wp > cmd > whoami` is covered
    without walking the tree); an IOC in the command line or the parent's
    command line (ties a grandchild to the `cmd /c ... > %TEMP%\o` loader
    that the exploit runs); an app pool account starting a SYSTEM process (any potato,
    renamed or not); a w3wp child or app pool process running from
    DropPathRegex (High, e.g. a side-loaded signed EXE in ProgramData); and
    compiler command lines with injection characters.
    PrecedingCompile is the last w3wp `vbc` / `csc` start within
    CompileWindowSec: a process right after a compile is High. Normal helpers
    (BenignChildRegex) are skipped but their children are not. `w3wp -> vbc`
    is kept as Low. Security 4663 carrier reads (needs SACLs). Exchange app
    pools run as SYSTEM, so for Exchange only direct children and IOC
    matches apply.
  - LiveProcesses: running processes up to four levels below w3wp.exe,
    processes running as an app pool account, app pool -> SYSTEM children,
    IOC command lines (own or parent) and reported tools in Windows\Temp,
    with the parent's name, command line and user. One running from
    DropPathRegex is High.
  - Network: live connections to reported C2 addresses.
  - PowerShellEvents: Windows PowerShell 400 (full command line, on by
    default) and Operational 4104 script blocks (PowerShell 5 and 7).
    -EncodedCommand is decoded and searched too. Matches lists each
    PowerShellRules rule that hit with the text it matched (first match per
    rule), MatchedRules the rule names, and IOCMatch the CommandLineRegex
    text that matched. AppPoolUser = 4104 run as S-1-5-82-*. High = an IOC,
    or an app pool user with a rule hit. Medium = app pool user or a
    MachineKey hit. Low rows need IncludeLowFidelity.
  - UsnJournal: USN journal records on every NTFS drive matching UsnPathRegex,
    one row per file, including files already deleted: WritableProbe
    (zz_probe.txt create/delete pairs show which folders were writable),
    CommandOutput (Overwrites on %TEMP%\o roughly counts commands),
    ReportedWebShellName, Tooling, WebScriptChange in web roots and CodeGen
    (.vb / compiler files). The $J often only covers hours to weeks.
  - AspNetErrors: ASP.NET 1309 / 1310 events with NemesIIS traces in the
    exception (WinSxS carrier, \...\ traversal or "leading .. to exit above
    the top directory", injected VB, proof-of-concept markers, encoded quotes). Encoded
    quotes in the request followed by these errors are a strong signal.
    IncludeAllAspNetErrors returns every 1309 / 1310.
  - AccountsAndPersistence: account creation and group membership changes
    (4720/4728/4732/4756), scheduled tasks (4698) and services (7045) after
    DateAfter, plus local accounts matching AccountNameRegex (`svc_iis*`, `nmsadm`; task
    names such as `NmsRna*` match too).
    Kept when the account matches AccountNameRegex, the subject is an app
    pool, the task command / service image path matches CommandLineRegex or
    PersistenceRegex, or an account was created or added to a group.
    Routine activity (LAPS password changes, MDM, GPO and Office tasks,
    backup and vendor services) is dropped unless IncludeAllPersistence.
    Repeated registrations collapse to one row with FirstSeen, LastSeen
    and Count.
  - IISModules: how IIS implants persist. Native modules (globalModules),
    ISAPI filters and ISAPI extension handlers in applicationHost.config,
    and managed modules / handlers in applicationHost.config and site /
    framework web.config files. Native DLLs are checked with Authenticode
    (IIS, Microsoft product and vendor modules are signed). High = unsigned
    or untrusted DLL created or modified after DateAfter or in a writable
    folder; Medium = any other unsigned DLL, or a new DLL from a
    non-Microsoft signer. Managed types outside DefaultManagedTypeRegex are
    Medium when the registering config changed after DateAfter (find the
    assembly in the site bin folder). IncludeAllModules lists everything.
  - Crashes: bug check 0x3B / 0x12E (IIS2Bleed can crash HTTP.sys). Other
    bug checks, unexpected shutdowns and dump files need IncludeLowFidelity.
  - AuthBypassLogs: CVE-2026-105519 (IIS path equivalence access bypass)
    heuristic. Reads deny rules (users="?" or "*") from every web.config in
    each IIS application, then lists successful (200) requests with no
    logged user to those paths, per client and URI. OddPath (Medium) marks
    URIs with path equivalence style anomalies. No public exploit indicators
    exist yet, so review these rather than treat them as detections. If IIS
    does not log Forms authenticated users in cs-username, legitimate page
    views also appear: compare against known users' client IPs.
  - ViewStateEvents: ASP.NET event 1316. A forged ViewState with the correct
    leaked key does NOT log this.

  Notes:

  - Default timeout is 30 minutes (resources timeout 1800). Large IIS log
    sets, USN journals and web roots can exceed Velociraptor's 10 minute
    default.
  - IIS logs are discovered on all drives: applicationHost.config, the
    HTTP.sys ErrorLoggingDir registry value and a search of fixed drives.
  - Log fields come from each file's #Fields header, so custom W3C field sets parse correctly.
  - `w3wp.exe -> vbc.exe` alone is normal dynamic compilation (Low).
  - YARA rules: Huntress gist rules, the Nextron signature-base temp file
    rule by Florian Roth and X__Junior (DRL 1.1), and local additions.

reference:
  - https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet
  - https://censys.com/advisory/cve-2026-105519
  - https://gist.github.com/4ndr3w6/d9fbb54f63a38c32ba7817ac47c531b8
  - https://gist.github.com/4ndr3w6/f145c029cba3dadc64c6caeb9c4357f1
  - https://github.com/Neo23x0/signature-base/blob/master/yara/expl_nemesiis_cve_2026_142748.yar
  - https://iis2bleed.com/
  - https://www.blumira.com/blog/iis2bleed-cve-2026-145705-blumira-sees-active-exploitation-of-iis-servers

type: CLIENT

resources:
  timeout: 1800

precondition: |
  SELECT OSPath FROM glob(
    globs=expand(path='''%SystemRoot%\System32\inetsrv\config\applicationHost.config'''))

parameters:
  - name: LogGlobs
    description: Comma separated log globs.
    default: '%SystemDrive%\inetpub\logs\LogFiles\*\*.log,%SystemRoot%\System32\LogFiles\HTTPERR\*.log'
  - name: DiscoverLogDirs
    description: Also add log directories configured in applicationHost.config and the HTTP.sys ErrorLoggingDir registry value.
    type: bool
    default: Y
  - name: AppHostConfig
    default: '%SystemRoot%\System32\inetsrv\config\applicationHost.config'
  - name: SearchAllDrives
    description: Also search every fixed drive for IIS log folders (DriveRelativeLogGlobs).
    type: bool
    default: Y
  - name: DriveRelativeLogGlobs
    description: Comma separated globs appended to each fixed drive letter. `**5` limits recursion to 5 levels.
    default: \inetpub\logs\LogFiles\*\*.log,\**5\W3SVC*\*.log,\**5\HTTPERR\httperr*.log
  - name: DateAfter
    description: Only logs modified, and requests logged, after this time (UTC).
    type: timestamp
    default: "2026-12-01T00:00:00Z"
  - name: IncludeLowFidelity
    description: Include LongPath padding hits (noisy on apps with long URLs).
    type: bool
  - name: BreakoutRegex
    type: regex
    default: '\s/:[^\s,]{1,9},1\)'
  - name: VBConstructorRegex
    type: regex
    default: 'Shared.{1,3}Sub.{1,3}New.*HttpContext\.Current\.Response'
  - name: GuardRepairRegex
    type: regex
    default: 'Sub.{1,3}R\(__ctrl\).{1,3}#Const.{1,3}P=1.{1,3}#EndIf'
  - name: CarrierRegex
    type: regex
    default: '(/\.\.\.){3,}/Windows/WinSxS/|aspnet_webadmin_b03f5f7f11d50a3a'
  - name: MarkerRegex
    type: regex
    default: 'NEMESIIS|__NEM_|NMS-[0-9a-f]{4}|X-Marker|nmsldr'
  - name: LoaderReadbackRegex
    type: regex
    default: '/o_[a-z0-9]{6}\.txt\s'
  - name: CookielessRegex
    type: regex
    default: '/\(X\(A\)\)/'
  - name: LongPathRegex
    type: regex
    default: '\s/[^\s?]{250,}\s'
  - name: EncodedQuoteRegex
    description: Encoded or curly quote and line separator characters in the request (the injection characters). Medium on its own.
    type: regex
    default: '%u(0022|201[cd]|ff02|202[89])|%E2%80%(9C|9D|A8|A9)|%EF%BC%82|\x{201C}|\x{201D}|\x{FF02}|\x{2028}|\x{2029}'
  - name: VBDirectiveRegex
    description: VB preprocessor directives in the request (`#If`, `#Const`, `#ExternalSource`), used by the comment breakout and its variants. High tier.
    type: regex
    default: '(#|%23)(If|Const|End.?If|ExternalSource)\b'
  - name: PaddingRegex
    description: Padding that pushes the path over 259 characters (long `\..` runs, `ssss` filler). Low on its own.
    type: regex
    default: '((\\|%5c)\.\.){6,}|s{40,}'
  - name: SourceIPRegex
    description: Published NemesIIS exploitation source addresses, matched as a whole field of the log line. Medium on its own.
    type: regex
    default: '(^|\s)(64\.176\.59\.221|89\.40\.145\.75|112\.25\.169\.110|154\.201\.91\.13|85\.155\.14\.17|168\.144\.137\.247)(\s|$)'
  - name: W3CFieldRegex
    description: Fallback IIS W3C field order for log files without a #Fields header (lines are normally parsed from each file's header, see W3CFieldGroups).
    type: regex
    default: '^(?P<Date>\d{4}-\d\d-\d\d) (?P<Time>\d\d:\d\d:\d\d) (?P<ServerIP>\S+) (?P<Method>[A-Z]+) (?P<UriStem>\S+) (?P<UriQuery>\S+) (?P<Port>\d+) (?P<Username>\S+) (?P<ClientIP>\S+) (?P<UserAgent>\S+) (?P<Referer>\S+) (?P<Status>\d{3}) (?P<SubStatus>\d+) (?P<Win32Status>\d+)(?: (?P<TimeTaken>\d+))?'
  - name: W3CFieldGroups
    description: IIS / HTTPERR #Fields names mapped to output columns. NemesIISLogs builds each file's line regex from its #Fields header; fields not listed are matched and dropped.
    type: csv
    default: |
      Field,Group
      date,Date
      time,Time
      s-ip,ServerIP
      cs-method,Method
      cs-uri-stem,UriStem
      cs-uri,UriStem
      cs-uri-query,UriQuery
      s-port,Port
      cs-username,Username
      c-ip,ClientIP
      c-port,ClientPort
      cs(User-Agent),UserAgent
      cs(Referer),Referer
      sc-status,Status
      sc-substatus,SubStatus
      sc-win32-status,Win32Status
      time-taken,TimeTaken
      sc-bytes,ScBytes
      cs-bytes,CsBytes
      s-reason,Reason
      X-Forwarded-For,XForwardedFor
  - name: HttpErrFieldRegex
    description: HTTP.sys error log (HTTPERR) fields. `streamid` is only logged by Server 2016 and later. `cs-uri` includes the query.
    type: regex
    default: '^(?P<Date>\d{4}-\d\d-\d\d) (?P<Time>\d\d:\d\d:\d\d) (?P<ClientIP>\S+) (?P<ClientPort>\S+) (?P<ServerIP>\S+) (?P<Port>\S+) (?P<Version>\S+) (?P<Method>\S+) (?P<UriStem>\S+) (?:(?P<StreamId>\S+) )?(?P<Status>\d{3}|-) (?P<SiteId>\S+) (?P<Reason>\S+) (?P<Queue>\S+)\s*$'
  - name: HttpErrReachedAppRegex
    description: HTTPERR reasons where the request was handed to the application pool. Any other reason means HTTP.sys rejected it before ASP.NET.
    type: regex
    default: 'Connection_Abandoned_By_(AppPool|ReqQueue)|AppOffline|AppPoolTimer|AppShutdown|Disabled'
  - name: Workers
    type: int
    default: 4
  - name: AuthBypassAfter
    description: AuthBypassLogs requests after this time (UTC).
    type: timestamp
    default: "2026-11-01T00:00:00Z"
  - name: DenyRegex
    description: Configuration based access restriction (deny anonymous or all users).
    type: regex
    default: '<deny\s[^>]*users\s*=\s*"[^"]*[?*]'
  - name: PublicPathRegex
    description: Requests to ignore in AuthBypassLogs (login pages and static content), unless the URI also matches OddPathRegex.
    type: regex
    default: '(login|logon|logout|logoff|signin|signout)\.aspx$|\.(css|js|png|gif|jpe?g|ico|svg|woff2?|ttf|eot|map)$|(WebResource|ScriptResource)\.axd$'
  - name: OddPathRegex
    description: Path equivalence style anomalies used to prioritise AuthBypassLogs rows.
    type: regex
    default: '%|;|::|\\|//|~|\.$|\.\./|/\./|[ +]$'
  - name: IIS2BleedAfter
    description: IIS2Bleed sources (logs, crashes, ViewState events) after this time (UTC).
    type: timestamp
    default: "2026-11-01T00:00:00Z"
  - name: ShortNameRegex
    description: 8.3 short name in the URI stem.
    type: regex
    default: '~\d+(\.[^/\s]{0,3})?(/|$)'
  - name: ConfigShortNameRegex
    description: Short names of config files targeted by the chain.
    type: regex
    default: '/(WEB|MACHIN|CONNEC|APPSET)[^/]{0,3}~\d+\.CON(/|$)'
  - name: IncludeShortNameOnly
    description: Also report clients with short name requests but no 206 (scanner noise).
    type: bool
  - name: SystemEvtx
    default: '%SystemRoot%\System32\winevt\Logs\System.evtx'
  - name: ApplicationEvtx
    default: '%SystemRoot%\System32\winevt\Logs\Application.evtx'
  - name: DumpGlobs
    default: '%SystemRoot%\Minidump\*.dmp,%SystemRoot%\MEMORY.DMP,%SystemRoot%\LiveKernelReports\**\*.dmp'
  - name: DiscoverTempDirs
    description: Also search custom ASP.NET tempDirectory locations (any drive) found in web.config files.
    type: bool
    default: Y
  - name: FrameworkWebConfigGlob
    description: Framework level web.config files, checked for a custom tempDirectory.
    default: '%SystemRoot%\Microsoft.NET\Framework*\v*\Config\web.config'
  - name: CodeGenGlobs
    description: Comma separated globs for ASP.NET code generation roots. Add any custom tempDirectory.
    default: '%SystemRoot%\Microsoft.NET\Framework*\v*\Temporary ASP.NET Files\**'
  - name: CodeGenFileRegex
    type: regex
    default: '\.(vb|dll|cmdline|rsp|out|err|compiled)$'
  - name: TempGlobs
    description: Comma separated globs for dropped file locations. App pools write to their own profile TEMP (`> %TEMP%\o`), so profile temp folders are included.
    default: '%SystemRoot%\Temp\*,%SystemDrive%\Users\*\AppData\Local\Temp\*,%SystemRoot%\ServiceProfiles\*\AppData\Local\Temp\*,%SystemRoot%\System32\config\systemprofile\AppData\Local\Temp\*'
  - name: TempFileRegex
    type: regex
    default: '^(o_[a-z0-9]{6}\.txt|[oe]|nmx_[0-9a-f]{8}\.txt|nem_[0-9a-f]{8}\.txt|zz_probe\.txt|KB\d+\.tmp|gp\.exe|iis2\.exe|finalnimagent\.exe|svchost\.exe|conhost\.exe|nm-helper\.exe|install\.ps1|nc\.ps1|nms\d+\.txt|nemesis_part_\d+\.txt|nemesis_collect\.ps1|p\.ps1|ps_[0-9a-f]{8}\.dat|biont_status\.log|hwa_status\.log|config_oegzvp\.tmp|chrome-\d+\.exe|.+\.sys|.+\.bat)$'
  - name: SysmonEvtxGlob
    default: '%SystemRoot%\System32\winevt\Logs\Microsoft-Windows-Sysmon*Operational.evtx'
  - name: SecurityEvtxGlob
    default: '%SystemRoot%\System32\winevt\Logs\Security.evtx'
  - name: ParentRegex
    type: regex
    default: '\\w3wp\.exe$'
  - name: ProcessEventLogs
    description: Parse Sysmon and Security event logs in ProcessEvents. Turn off to skip large Security.evtx files.
    type: bool
    default: Y
  - name: BenignChildRegex
    description: Normal processes under w3wp or app pool accounts (compilation, console host, error reporting, PHP FastCGI, ASP.NET Core). Their own children are still reported.
    type: regex
    default: '(^|\\)(csc|vbc|cvtres|conhost|werfault|wermgr|php-cgi|dotnet)\.exe$'
  - name: WritablePathRegex
    description: Writable or staging folders. A BenignChildRegex name running from here is not treated as benign.
    type: regex
    default: '\\(Windows\\Temp|AppData\\Local\\Temp|Users\\Public|ProgramData|PerfLogs|Windows\\Tasks|inetpub\\wwwroot)\\'
  - name: DropPathRegex
    description: Staging folders. A w3wp child or app pool process running from here is High in ProcessEvents and LiveProcesses (web roots are left out because some sites run helpers from their bin folder).
    type: regex
    default: '\\(Windows\\Temp|AppData\\(Local\\Temp|Roaming)|Users\\Public|ProgramData|PerfLogs|Windows\\Tasks)\\'
  - name: CompilerRegex
    type: regex
    default: '\\(csc|vbc)\.exe$'
  - name: CompilerOddCharRegex
    description: Curly quote and line separator characters in a compiler command line (injection hint).
    type: regex
    default: '\x{201C}|\x{201D}|\x{2028}|\x{2029}|\x{FF02}'
  - name: SystemUserRegex
    description: SYSTEM account name, including localised forms.
    type: regex
    default: '\\SYST[EÈ]ME?$'
  - name: CompileWindowSec
    description: A process within this many seconds after a w3wp compile is High.
    type: int
    default: 120
  - name: CommandLineRegex
    description: High confidence command line indicators, any parent.
    type: regex
    default: '\\Windows\\TEMP\\o_[a-z0-9]{6}\.txt|set /a \d{8}-1|set /a \d{4}\+\d{4}|echo RCE:|NEMESIIS|__NEM_|\\Temp\\KB\d+\.tmp|findstr.{1,40}connectionString.{1,120}machineKey|GodPotato|\\Temp\\gp\.exe|\\Temp\\svchost\.exe|svchost\.exe"?\s+--bypass|nm-helper|ConPtyShell|[\\/\s"'']install\.ps1|moneroocean|129\.226\.91\.205|38\.102\.85\.181|45\.39\.198\.18|sslip\.io|kaquanhao\.oss-cn-hongkong|\\(Users\\Public|ProgramData)\\pwsh\.exe|\\ProgramData\\[a-z]\.bat|180\.71\.194\.241|45\.86\.68\.64|182\.255\.88\.100|43\.163\.227\.71|149\.104\.111\.71|infraestrutura-dab\.workers\.dev|nemesis-relay|filebin\.net|ValidationKeyInternal|DecryptionKeyInternal|AutoGenKey|aspnet_regiis.{1,40}-pd|key=clear|-f\s*\[char\]47|https?:\{0\}\{0\}|zz_probe|nmx_[0-9a-f]{8}|nem_[0-9a-f]{8}|\\Temp\\iis2\.exe|finalnimagent|svc_iis|>\s*%TEMP%\\[oe](\s|$)|\b(findstr|find|Select-String|sls)\b.{0,200}(machineKey|validationKey|decryptionKey|DATABASE_URL|AWS_SECRET_ACCESS_KEY|aws_access_key_id)|169\.254\.169\.254|metadata\.google\.internal|/metadata/identity/oauth2|nemesis_collect|nemesis_part_\d+|\\Temp\\nms\d+\.txt|nms-6f2a91c4|NEM_C2|\\Temp\\ps_[0-9a-f]{8}\.dat|,\s*PsRun\b|\bnmsldr\b|\bnmsadm\b|NmsRna|gps\.enc|(takeown|icacls)(\.exe)?"?\s.{0,120}\\WinSxS\\|\\ProgramData\\DeviceHealth_[^\\]+\\project\.xml|DeviceHealth_marker_|\\Temp\\H_[^\\]+\\marker\.txt|fltmc(\.exe)?"?\s+unload\s+Wd(Filter|NisDrv|Boot)|(Set|Add)-MpPreference.{0,120}-(Exclusion|Disable)|CMSTPLUA|3E5FC7F9-9A51-4367-9063-A120244FBEC7|DWriteCreateFactory|biont_status\.log|hwa_status\.log|config_oegzvp|ZV7HqjIjz5|WinWatchdog|avkiller|\\ProgramData\\winsvc\.exe|hdbnljaf-|zzWsLgp|suFvKXWtWck|\\ProgramData\\\.k-|\\ProgramData\\b\\wx\.exe|\\ProgramData\\netsvc\\|\\Temp\\Chrome-\d+\.exe|-start\s+-restart\s+-c\b|WinRing0|supportxmr|hashvault\.pro|alphaprod\.s3\.amazonaws\.com|destined_for_your_love|yuetu\.xin|MicrosoftEdgeUpdateTask[0-9a-f]{4}\b|\\MicrosoftEdgeUpdate\.cmd|\\[0-9a-f]{8}_svc\.cmd|EdgeComponentStaging|fDenyTSConnections.{0,60}(/d\s+0\b|0x0\b|-Value\s+0\b)|SpecialAccounts\\UserList|schtasks(\.exe)?"?\s.*/sc\s+once.*/ru\s+"?system|schtasks(\.exe)?"?\s.*/ru\s+"?system.*/sc\s+once|pinggy\.io|trycloudflare\.com|cloudflared(\.exe)?"?\s+tunnel|mshta(\.exe)?"?\s+https?://|certutil(\.exe)?"?\s.{0,60}-(urlcache|decode)\b|c("|\^)+e("|\^)*r("|\^)*t("|\^)*u|(^|\\)dllhost\.exe"?\s*$|\\(ProgramData|Windows\\Temp|Users\\Public|AppData\\(Local|Roaming))\\([^\\]+\\)?(SmadavProtect(32|64)|ZoomOutlookMAPI64|WDSEnum)\.exe|\\AppData\\Roaming\\zoom\.exe|\\Temp\\W\d+\\zoom\.exe|(^|[^0-9.])(179\.43\.175\.22|179\.43\.140\.215|38\.33\.137\.165|144\.31\.6\.10|198\.200\.58\.21|2\.57\.122\.129|172\.245\.80\.44|132\.243\.175\.158|38\.76\.210\.37|134\.255\.225\.217|198\.211\.104\.54|45\.12\.53\.205|170\.39\.193\.185|43\.240\.222\.129)([^0-9]|$)'
  - name: C2IPRegex
    type: regex
    default: '^(149\.104\.111\.71|129\.226\.91\.205|38\.102\.85\.181|45\.39\.198\.18|180\.71\.194\.241|45\.86\.68\.64|182\.255\.88\.100|43\.163\.227\.71|179\.43\.175\.22|179\.43\.140\.215|38\.33\.137\.165|144\.31\.6\.10|198\.200\.58\.21|2\.57\.122\.129|172\.245\.80\.44|132\.243\.175\.158|38\.76\.210\.37|134\.255\.225\.217|198\.211\.104\.54|45\.12\.53\.205|170\.39\.193\.185|43\.240\.222\.129)$'
  - name: CompiledPayloadRegex
    description: Content of a .compiled file that points to a NemesIIS payload (request path or WinSxS carrier).
    type: regex
    default: 'WinSxS|aspnet_webadmin|Shared.{1,8}Sub.{1,8}New|HttpContext\.Current|R\(__ctrl\)|#Const|\x{201C}|\x{201D}|\x{2028}|&#x(201c|201d|2028);'
  - name: WebShellExtraGlobs
    description: Comma separated extra globs to sweep for web shells (site roots and `\inetpub` on every fixed drive are always included).
    default: ""
  - name: WebShellFileRegex
    description: Server side script and config file names YARA scanned for web shells (any date).
    type: regex
    default: '\.(aspx|ashx|asmx|asax|ascx|asp|asa|cer|cdx|cshtml|vbhtml|svc|soap|config)$'
  - name: WebShellExcludeRegex
    type: regex
    default: '\\inetpub\\(logs|history|temp)\\'
  - name: WebShellMaxSize
    type: int
    default: 5242880
  - name: KnownWebShellNameRegex
    description: Web shell file names reported in NemesIIS intrusions.
    type: regex
    default: '^(ant|nxw3b|h|w[0-9a-f]{6,16}|_vti_[0-9a-f]{6})\.aspx$'
  - name: ReportRecentWebFiles
    description: Also list RecentFileRegex files created or modified after DateAfter without a detection (Low; Medium for a new self-registering bin DLL).
    type: bool
    default: Y
  - name: UploadWebShellHits
    description: Upload files with a YARA hit or a reported web shell name.
    type: bool
    default: Y
  - name: WebCodeRegex
    description: Compiled and source code in site folders that is listed when new (bin DLLs, App_Code sources). Not YARA scanned for web shells.
    type: regex
    default: '\\(bin\\[^\\]+\.dll|App_Code\\.+\.(cs|vb))$'
  - name: RecentFileRegex
    description: File names WebShells lists when created or modified after DateAfter without a detection (configs are excluded; add config to include them).
    type: regex
    default: '\.(aspx|ashx|asmx|asax|ascx|asp|asa|cer|cdx|cshtml|vbhtml|svc|soap|cs|vb|dll)$'
  - name: BulkChangeCount
    description: This many or more date only files changed within one BulkChangeWindowSec window collapse into one BulkChange row (deployment or update).
    type: int
    default: 10
  - name: BulkChangeWindowSec
    type: int
    default: 120
  - name: IncludeSignedDlls
    description: WebShells also lists new bin DLLs with a trusted Authenticode signature.
    type: bool
  - name: MicrosoftSignerRegex
    description: Signer of IIS and Windows module DLLs.
    type: regex
    default: 'O=Microsoft Corporation'
  - name: DefaultManagedTypeRegex
    description: .NET module and handler types from the framework and Microsoft products, not reported by IISModules.
    type: regex
    default: '^(System\.(Web|ServiceModel|IdentityModel|Activities|Workflow)\.|Microsoft\.(AspNet|Owin|Web|ApplicationInsights|Exchange|SharePoint|Office|IdentityModel|ReportingServices)\.)'
  - name: IncludeAllModules
    description: IISModules returns every registered module, filter and handler (Microsoft signed and default types included).
    type: bool
  - name: AppPoolSidRegex
    description: SIDs of IIS application pool identities (IIS APPPOOL\<pool>).
    type: regex
    default: '^S-1-5-82-'
  - name: PowerShellEvtxGlobs
    description: Comma separated. Windows PowerShell 400 records the full command line (HostApplication) and is on by default. Operational 4104 logs script blocks, and auto-logs suspicious ones (Add-Type, NonPublic reflection, ...) even when script block logging is off.
    default: '%SystemRoot%\System32\winevt\Logs\Windows PowerShell.evtx,%SystemRoot%\System32\winevt\Logs\Microsoft-Windows-PowerShell%4Operational.evtx,%SystemRoot%\System32\winevt\Logs\PowerShellCore%4Operational.evtx'
  - name: PowerShellRules
    description: PowerShell content rules. Each matching Rule is reported with the text it matched (first match per rule). A row needs a rule hit plus an app pool user, a CommandLineRegex IOC, a MachineKey hit or IncludeLowFidelity.
    type: csv
    default: |
      Rule,Regex
      EncodedCommand,"\s-e(c|n[a-z]*)?\s+[A-Za-z0-9+/=]{16,}"
      FromBase64,"FromBase64String"
      InvokeExpression,"\biex\b|Invoke-Expression"
      WebRequest,"\birm\b|Invoke-RestMethod|\biwr\b|Invoke-WebRequest|DownloadString|DownloadFile|Net\.WebClient|Start-BitsTransfer"
      FormatSlash,"\[char\]47|\{0\}\{0\}"
      MachineKey,"ValidationKeyInternal|DecryptionKeyInternal|machineKey|AutoGenKey|aspnet_regiis.{1,40}-pd"
      WebConfigAccess,"WebConfigurationManager|connectionString|web\.config\b"
      Reflection,"NonPublic|BindingFlags|GetProperty\(|GetField\(|Add-Type\s+-AssemblyName\s+System\.Web"
      WritableProbe,"zz_probe|GetDirectories|WriteAllText"
      AccountChange,"New-LocalUser|Add-LocalGroupMember|net1?(\.exe)?\s+(user|localgroup)\s.*/add|svc_iis"
  - name: PayloadRules
    description: What the code in an exploit request does. NemesIISLogs reports every matching Action; a request with none is a plain vulnerability check. Matched on the raw log line (spaces are + or %20).
    type: csv
    default: |
      Action,Regex
      VulnCheck,"NEMESIIS-RCE|__NEM_|NEMESIIS:"
      Recon,"AppDomainAppPath|AppDomainAppVirtualPath|AppDomainAppId|Directory\.Get(Files|Directories)|GetLogicalDrives|Environment\.(UserName|OSVersion|GetEnvironmentVariable)|WindowsIdentity|ServerVariables|MapPath"
      KeyTheft,"MachineKeySection|ValidationKey|DecryptionKey|s_autogenKeys|GetApplicationConfig|MachineKey\.(Encode|Decode|Protect|Unprotect)|AutoGenKey|\)\.(Validation|Decryption|CompatibilityMode)\b|GetHashCode\(HttpRuntime\.AppDomainApp(VirtualPath|Id)\)"
      CommandExec,"Diagnostics\.Process|ProcessStartInfo|WScript\.Shell|Interaction\.Shell|cmd\.exe|powershell"
      OutputReadback,"WriteFile\(|TransmitFile|ReadAllText|ReadAllBytes|o_[a-z0-9]{6}\.txt"
      FileWrite,"WriteAllText|WriteAllBytes|AppendAllText|File\.(Create|Copy|Move)|FileStream|SaveAs\("
      Download,"WebClient|DownloadFile|DownloadData|DownloadString|HttpWebRequest|HttpClient|WebRequest\.Create"
      InMemoryLoad,"Assembly\.Load|CurrentDomain\.Load|Activator\.CreateInstance|Reflection\.Emit|CompileAssemblyFromSource|CodeDom"
      Reflection,"GetMethod\(|GetField\(|GetProperty\(|\.Invoke\(|BindingFlags"
      Persistence,"schtasks|sc(\.exe)?(\+|%20|\s)create|New-Service|Register-ScheduledTask|net1?(\.exe)?(\+|%20|\s)(user|localgroup)|CurrentVersion\\Run"
      InputFromRequest,"Request\.(Headers|Form|Cookies|InputStream|Params|QueryString)\("
  - name: UsnPathRegex
    description: USN journal paths to report (OR branches; matched with and without a leading separator). NemesIIS file names anywhere, %TEMP%\o / e and dropped tools in temp folders, scripts and configs in web roots, and VB / compiler files in Temporary ASP.NET Files.
    type: regex
    default: '(^|\\)(o_[a-z0-9]{6}\.txt|zz_probe\.txt|nmx_[0-9a-f]{8}\.txt|nem_[0-9a-f]{8}\.txt|KB[0-9]+\.tmp|w[0-9a-f]{6,16}\.aspx|_vti_[0-9a-f]{6}\.aspx|h\.aspx|nms[0-9]+\.txt|nemesis_part_[0-9]+\.txt|nemesis_collect\.ps1|ps_[0-9a-f]{8}\.dat|chrome-[0-9]+\.exe|biont_status\.log|hwa_status\.log|config_oegzvp\.tmp|MicrosoftEdgeUpdate\.cmd|[0-9a-f]{8}_svc\.cmd|gp\.exe|iis2\.exe|finalnimagent\.exe|nm-helper\.exe|install\.ps1|nc\.ps1)$|(^|\\)(Windows\\Temp|AppData\\Local\\Temp)\\([oe]|svchost\.exe|conhost\.exe)$|(^|\\)(inetpub|Web\\RDWeb|FrontEnd\\HttpProxy|ClientAccess|aspnet_client|App_Code|Web Server Extensions\\[0-9]+\\TEMPLATE\\LAYOUTS|Microsoft Office Web Apps|Citrix\\Receiver StoreFront)\\.*\.(aspx|ashx|asmx|asax|ascx|asp|asa|cer|cdx|cshtml|vbhtml|svc|soap|rem|config)$|\\Temporary ASP\.NET Files\\.*\.(vb|cmdline|out|err)$|\\DeviceHealth_[^\\]+\\project\.xml$|\\Temp\\H_[^\\]+\\marker\.txt$|\\(ProgramData|AppData\\Roaming|Windows\\Temp|Users\\Public)\\([^\\]+\\)?(SmadHook(32|64)c|WINMM|WDSCLIENTAPI)\.dll$'
  - name: IncludeAllAspNetErrors
    description: AspNetErrors returns every ASP.NET 1309 / 1310 event after DateAfter, not only those with NemesIIS indicators.
    type: bool
  - name: AccountNameRegex
    description: Local account, scheduled task and service names reported in NemesIIS intrusions.
    type: regex
    default: '(^|\\)(svc_iis|svc32$|nmsadm$|NmsRna|MicrosoftEdgeUpdateTask[0-9a-f]{4}$|WinWatchdog$|WinComponent$|WinUpdate$|ZV7HqjIjz5)'
  - name: PersistenceRegex
    description: Task command lines and service image paths reported by AccountsAndPersistence (staging folders, encoded or download commands, LOLBins).
    type: regex
    default: '\\(Windows\\Temp|AppData\\Local\\Temp|Users\\Public|PerfLogs|Windows\\Tasks|inetpub|Temporary ASP\.NET Files)\\|\\ProgramData\\[^\\]+\.(exe|dll|bat|cmd|ps1|vbs|js|hta)\b|\s-e(c|nc|ncodedcommand)?\s+[A-Za-z0-9+/=]{16,}|FromBase64String|DownloadString|DownloadFile|\biex\b|Invoke-Expression|Invoke-WebRequest|\birm\b|\biwr\b|certutil|bitsadmin|mshta|regsvr32\s.*(/i:|scrobj)|https?://|\\AppData\\Roaming\\[^\\]+\.exe|MSBuild(\.exe)?"?\s+\S*\\ProgramData\\|WinRing0'
  - name: IncludeAllPersistence
    description: AccountsAndPersistence returns every account, task and service event after DateAfter (routine LAPS, MDM, GPO and vendor activity included).
    type: bool
  - name: UsnIncludeVSS
    description: UsnJournal also parses Volume Shadow Copies (older journal history; slower, and files appear once per copy).
    type: bool
  - name: YaraRule
    type: yara
    default: |
      rule NemesIIS_VB_CodeDOM_Breakout {
        meta:
          description = "Generated VB source with NemesIIS comment breakout (strict)"
          reference = "https://gist.github.com/4ndr3w6/d9fbb54f63a38c32ba7817ac47c531b8"
        strings:
          $external = "#ExternalSource(" ascii wide nocase
          $constructor = "Shared Sub New" ascii wide nocase
          $context = "HttpContext.Current.Response" ascii wide nocase
          $winsxs_f = "/Windows/WinSxS/" ascii wide nocase
          $winsxs_b = "\\Windows\\WinSxS\\" ascii wide nocase
          $webadmin = "aspnet_webadmin" ascii wide nocase
          $page_f = "/default.aspx" ascii wide nocase
          $page_b = "\\default.aspx" ascii wide nocase
          $guard_if = "#If P=0" ascii wide nocase
          $guard_sub = "Sub R(__ctrl)" ascii wide nocase
          $guard_const = "#Const P=1" ascii wide nocase
          $guard_end = "#EndIf" ascii wide nocase
          $q8l = { E2 80 9C }
          $q8r = { E2 80 9D }
          $ls8 = { E2 80 A8 }
          $q16l = { 1C 20 }
          $q16r = { 1D 20 }
          $ls16 = { 28 20 }
        condition:
          filesize < 5MB and $external and $constructor and $context and
          $webadmin and 1 of ($winsxs_*) and 1 of ($page_*) and
          2 of ($guard_*) and
          (($ls8 and 1 of ($q8*)) or ($ls16 and 1 of ($q16*)))
      }

      rule NemesIIS_VB_Carrier_Source_Loose {
        meta:
          description = "Generated VB source referencing WinSxS aspnet_webadmin carrier (loose, review)"
        strings:
          $external = "#ExternalSource(" ascii wide nocase
          $webadmin = "aspnet_webadmin_b03f5f7f11d50a3a" ascii wide nocase
          $winsxs_f = "/Windows/WinSxS/" ascii wide nocase
          $winsxs_b = "\\Windows\\WinSxS\\" ascii wide nocase
          $constructor = "Shared Sub New" ascii wide nocase
          $guard_sub = "Sub R(__ctrl)" ascii wide nocase
          $guard_const = "#Const P=1" ascii wide nocase
        condition:
          filesize < 5MB and $external and $webadmin and 1 of ($winsxs_*) and
          1 of ($constructor, $guard_sub, $guard_const)
      }

      rule NemesIIS_PoC_Generated_VB_Source {
        meta:
          description = "Public PoC generated VB source"
        strings:
          $ctor = "Shared Sub New" ascii wide
          $context = "Dim r=HttpContext.Current.Response" ascii wide
          $marker_a = "NEMESIIS-R" ascii wide
          $marker_b = "CE:" ascii wide
          $machine = "System.Environment.MachineName" ascii wide
          $header = "X-NemesIIS" ascii wide
          $flush = "r.Flush" ascii wide
          $end = "r.End" ascii wide
        condition:
          filesize < 5MB and all of them
      }

      rule NemesIIS_PoC_Compiled_DotNet_Assembly {
        meta:
          description = "Public PoC compiled App_Web assembly"
        strings:
          $clr = "BSJB" ascii
          $marker_a = "NEMESIIS-R" wide
          $marker_b = "CE:" wide
          $header = "X-NemesIIS" wide
          $machine = "MachineName" ascii
          $resp = "HttpResponse" ascii
        condition:
          uint16(0) == 0x5a4d and all of them
      }

      rule EXPL_NemesIIS_CVE_2026_142748_VB_Injection_Dec26 {
         meta:
            description = "Detects VB.NET code injected into a compiled ASP.NET page by NemesIIS (CVE-2026-142748) exploitation in generated sources and assemblies in Temporary ASP.NET Files"
            author = "Florian Roth, X__Junior"
            date = "2026-12-09"
            reference = "https://www.slcyber.io/research/nemesiis-writeup"
            score = 70
            license = "Detection Rule License 1.1 https://github.com/Neo23x0/signature-base/blob/master/LICENSE"
            id = "6b1d6fd3-1a98-42f8-8d54-7bfb2bff6f9e"
         strings:
            $sa1 = { E2 80 (9C | 9D) 2C [1-6] 29 E2 80 (A8 | A9) }
            $sa2 = { EF BC 82 2C [1-6] 29 E2 80 (A8 | A9) }
            $sb1 = "#ExternalSource(\"" ascii

            // App_Web_*.dll (UTF-16LE user strings with the virtual path of the page)
            $sc1 = { (1C | 1D) 20 2C 00 [2-12] 29 00 (28 | 29) 20 }
            $sc2 = { 02 FF 2C 00 [2-12] 29 00 (28 | 29) 20 }
         condition:
            (
               uint16(0) == 0x5a4d
               and filesize < 2MB
               and 1 of ($sc*)
            )
            or (
               filesize < 2MB
               and $sb1
               and 1 of ($sa*)
            )
      }

      rule CodeGen_AppWeb_Suspicious_Assembly {
         meta:
            description = "Compiled App_Web assembly with command or download strings (review against the page source)"
            author = "Matt Green - @mgreen27"
         strings:
            $a = "App_Web_" ascii
            $p1 = "ProcessStartInfo" ascii
            $w1 = "WebClient" ascii
            $d1 = "DownloadString" ascii
            $d2 = "DownloadFile" ascii
            $c1 = "cmd.exe" wide nocase
            $c2 = "powershell" wide nocase
            $c3 = "whoami" wide nocase
            $c4 = "/c " wide nocase
         condition:
            uint16(0) == 0x5a4d and $a and
            (($p1 and 1 of ($c*)) or ($w1 and 1 of ($d*)) or 2 of ($c*))
      }
  - name: WebShellYara
    type: yara
    default: |
      rule WebShell_Script_Process_Start {
         meta:
            description = "Server side script that starts a process and reads request data"
            author = "Matt Green - @mgreen27"
         strings:
            $p1 = "ProcessStartInfo" ascii nocase
            $p2 = "Process.Start(" ascii nocase
            $p3 = ".StartInfo.FileName" ascii nocase
            $p4 = "WScript.Shell" ascii nocase
            $r1 = "Request.Form" ascii nocase
            $r2 = "Request.QueryString" ascii nocase
            $r3 = "Request.Item" ascii nocase
            $r4 = "Request[" ascii nocase
            $r5 = "Request(" ascii nocase
            $r6 = "Request.Params" ascii nocase
            $r7 = "Request.Headers" ascii nocase
            $r8 = "Request.InputStream" ascii nocase
            $r9 = "Request.BinaryRead" ascii nocase
         condition:
            filesize < 5MB and 1 of ($p*) and 1 of ($r*)
      }

      rule WebShell_Script_Assembly_Loader {
         meta:
            description = "Loads a .NET assembly from request data (Godzilla, Behinder and similar)"
            author = "Matt Green - @mgreen27"
         strings:
            $l1 = "Assembly.Load(" ascii nocase
            $l2 = "Assembly.Load (" ascii nocase
            $i1 = "Request.BinaryRead" ascii nocase
            $i2 = "Request.InputStream" ascii nocase
            $i3 = "FromBase64String" ascii nocase
            $i4 = "TransformFinalBlock" ascii nocase
            $x1 = "CreateInstance" ascii nocase
            $x2 = "Session[" ascii nocase
            $x3 = "Session.Add(" ascii nocase
            $x4 = ".Equals(this)" ascii nocase
         condition:
            filesize < 5MB and 1 of ($l*) and 1 of ($i*) and 1 of ($x*)
      }

      rule WebShell_Script_Eval_Request {
         meta:
            description = "Evaluates request data (China Chopper, AntSword and classic ASP one liners)"
            author = "Matt Green - @mgreen27"
         strings:
            $e1 = /eval\s*\(?\s*Request/ nocase
            $e2 = /execute(global)?\s*\(?\s*Request/ nocase
            $j1 = /Language\s*=\s*"?\s*JScript/ nocase
            $j2 = "eval(" ascii nocase
            $j3 = "\"unsafe\"" ascii nocase
         condition:
            filesize < 5MB and (1 of ($e1, $e2) or ($j1 and $j2 and $j3))
      }

      rule WebShell_WebConfig_Embedded_Code {
         meta:
            description = "web.config with embedded server side code"
            author = "Matt Green - @mgreen27"
         strings:
            $xml = "<configuration" ascii nocase
            $code1 = "<%" ascii
            $code2 = "runat=\"server\"" ascii nocase
            $exec1 = "Response.Write" ascii nocase
            $exec2 = "eval(" ascii nocase
            $exec3 = "Execute(" ascii nocase
            $exec4 = "ExecuteGlobal" ascii nocase
            $exec5 = "CreateObject(" ascii nocase
            $exec6 = "WScript.Shell" ascii nocase
            $exec7 = "Process.Start" ascii nocase
         condition:
            filesize < 1MB and $xml and 1 of ($code*) and 1 of ($exec*)
      }

  - name: BinDllYara
    description: Applied to new unsigned site bin DLLs. Assemblies that run at application start (PreApplicationStartMethod) or register an HTTP module themselves (DynamicModuleUtility.RegisterModule) need no web.config change. A plain IHttpModule must be registered in a config (see IISModules).
    type: yara
    default: |
      rule DotNet_SelfRegistering_Assembly {
        meta:
          description = ".NET assembly that runs at application start or registers an HTTP module"
        strings:
          $start = "PreApplicationStartMethodAttribute" ascii
          $reg1 = "DynamicModuleUtility" ascii
          $reg2 = "RegisterModule" ascii
        condition:
          uint16(0) == 0x5A4D and filesize < 5MB and ($start or ($reg1 and $reg2))
      }

export: |
  -- 1. Log directories configured in applicationHost.config (any drive):
  --    site logFile, siteDefaults, centralW3CLogFile, centralBinaryLogFile
  LET ConfigGlobs = SELECT expand(path=Dir) + '\\**\\*.log' AS G
    FROM parse_records_with_regex(
      file=expand(path=AppHostConfig),
      regex='''logFile[^>]*?directory="(?P<Dir>[^"]+)"''')
    GROUP BY Dir

  -- 2. Relocated HTTP.sys error log directory
  LET HttpErrGlobs = SELECT expand(path=ErrorLoggingDir) + '\\**2\\httperr*.log' AS G
    FROM read_reg_key(globs='''HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\HTTP\Parameters''')
    WHERE ErrorLoggingDir

  -- 3. Common IIS log folder names on every fixed drive
  LET Drives = SELECT DeviceID
    FROM wmi(query="SELECT DeviceID FROM Win32_LogicalDisk WHERE DriveType = 3")

  LET DriveGlobs = SELECT * FROM foreach(row=Drives, query={
      SELECT DeviceID + _value AS G
      FROM foreach(row=split(string=DriveRelativeLogGlobs, sep_string=","))
    })

  LET AllGlobs = split(string=expand(path=LogGlobs), sep_string=",") +
      if(condition=DiscoverLogDirs, then=ConfigGlobs.G + HttpErrGlobs.G, else=[]) +
      if(condition=SearchAllDrives, then=DriveGlobs.G, else=[])

  -- IIS applications and their physical paths, from applicationHost.config
  LET AppHostText = read_file(filename=expand(path=AppHostConfig), length=20000000)

  LET SiteBodies = SELECT Body,
      parse_string_with_regex(string=SiteAttrs, regex='''\sid="(?P<Id>[0-9]+)"''').Id AS SiteId
    FROM parse_records_with_regex(accessor="data", file=AppHostText,
      regex='''(?s)<site\s(?P<SiteAttrs>[^>]*)>(?P<Body>.*?)</site>''')

  LET AppMap = SELECT * FROM foreach(row=SiteBodies, query={
      SELECT SiteId, AppPath, expand(path=PhysicalPath) AS PhysicalPath
      FROM parse_records_with_regex(accessor="data", file=Body,
        regex='''(?s)<application\s[^>]*?path="(?P<AppPath>[^"]*)"[^>]*>.*?<virtualDirectory\s[^>]*?path="/"[^>]*?physicalPath="(?P<PhysicalPath>[^"]*)"''')
    })

  -- Comma separated list of indicator names, empty entries removed
  LET Tidy(S) = regex_replace(
      source=regex_replace(source=S, re=",{2,}", replace=","),
      re="^,|,$", replace="")

  -- Folder part of a path, with trailing backslash
  -- stat() errors on a null path: return no row instead
  -- IIS / HTTPERR line fields from each log's #Fields header: sites can log
  -- sc-bytes, cs-bytes, X-Forwarded-For and others, and IIS writes
  -- sc-bytes / cs-bytes before time-taken. W3CFieldRegex / HttpErrFieldRegex
  -- are the fallback when a file has no header or a line does not fit it.
  LET FieldMap <= to_dict(item={
      SELECT Field AS _key, '(?P<' + Group + '''>\S+)''' AS _value
      FROM W3CFieldGroups })

  LET FieldsLine(P) = SELECT Line FROM parse_lines(filename=P)
    WHERE Line =~ '''^#Fields:''' LIMIT 1

  LET FieldParts(H) = SELECT get(item=FieldMap, field=_value) || '''\S+''' AS R
    FROM foreach(row=split(
      string=regex_replace(source=H, re='''^#Fields:\s*|\s+$''', replace=""),
      sep_string=" "))

  LET FieldRegex(H) = "^" + join(sep=" ", array=FieldParts(H=H).R)

  LET PickFields(A, L, E) = if(condition=A.Date, then=A,
      else=if(condition=E,
        then=parse_string_with_regex(string=L, regex=HttpErrFieldRegex),
        else=parse_string_with_regex(string=L, regex=W3CFieldRegex)))

  -- L: log line, H: the file's #Fields line, E: TRUE for an HTTPERR log
  LET ParseLine(L, H, E) = PickFields(L=L, E=E,
      A=if(condition=H,
           then=parse_string_with_regex(string=L, regex=FieldRegex(H=H))))

  LET StatOf(P) = SELECT * FROM if(condition=P,
      then={ SELECT OSPath, Size, Btime, Mtime FROM stat(filename=P) })

  LET DirOf(P) = regex_replace(source=str(str=P), re='''[^\\]+$''', replace="")

  -- Custom ASP.NET tempDirectory settings (any drive), read from site and
  -- framework web.config files
  LET SiteCfgGlobs = SELECT * FROM chain(
      a={ SELECT expand(path=P) + '\\web.config' AS G
          FROM parse_records_with_regex(file=expand(path=AppHostConfig),
               regex='''physicalPath="(?P<P>[^"]+)"''') GROUP BY P },
      b={ SELECT expand(path=P) + '\\*\\web.config' AS G
          FROM parse_records_with_regex(file=expand(path=AppHostConfig),
               regex='''physicalPath="(?P<P>[^"]+)"''') GROUP BY P },
      c={ SELECT expand(path=FrameworkWebConfigGlob) AS G FROM scope() })

  LET CustomTempDirs = SELECT expand(path=D) + '\\**' AS G
    FROM foreach(
      row={ SELECT OSPath FROM glob(globs=SiteCfgGlobs.G) },
      query={ SELECT D FROM parse_records_with_regex(file=OSPath,
                regex='''<compilation[^>]*?tempDirectory="(?P<D>[^"]+)"''') })
    GROUP BY D

  LET CodeGenGlobList = split(string=expand(path=CodeGenGlobs), sep_string=",") +
      if(condition=DiscoverTempDirs, then=CustomTempDirs.G, else=[])

sources:
  - name: CompromiseLevel
    query: |
      -- Nothing is collected here. This source carries the notebook cell
      -- below, which rolls the other sources up into one row per host with
      -- the highest compromise level reached (see the description).
      SELECT * FROM scope() WHERE FALSE
    notebook:
      - type: vql
        name: NemesIIS compromise level per host
        template: |
          /*
          # NemesIIS compromise level per host

          One row per host with the highest level reached and the evidence for it.

          | Level | Stage | Evidence |
          |---|---|---|
          | 1 | Attempted | Exploit requests in IIS logs only |
          | 2 | Reached compiler | Payload compiled, codegen YARA hit, ASP.NET injected code error, request naming a carrier this host has |
          | 3 | Code executed | Command output files, USN output traces, w3wp / app pool processes, PowerShell as an app pool, commands or output read back through the exploit (IIS log, 200 / 500 / 888) |
          | 4 | Hands-on | Output that is not canned recon or was written over 10+ minutes, tooling, folder probing, app pool -> SYSTEM, app pool PowerShell with download / key / encoded content, machine key theft, file write, download or in-memory load through the exploit (IIS log, 200 / 500 / 888) |
          | 5 | Active or persistent | Webshell on disk, new unsigned IIS module, persistence, live w3wp descendants or High live processes, C2 connections |

          Canned recon (a PID, whoami, hostname, systeminfo, set /a) proves code ran,
          not that an operator was involved. Check patch and reboot times: exploit
          requests after them cannot succeed.
          */
          LET A = "Windows.Detection.NemesIIS"

          -- In a flow notebook (N.F.<flow>-<client>) read only the sources that
          -- returned rows: source() logs "Not found" for the others
          LET InFlow <= NotebookId =~ '''^N\.F\.'''
          LET WithResults <= SELECT * FROM if(condition=InFlow, then={
              SELECT _value AS Name
              FROM foreach(row={
                  SELECT artifacts_with_results
                  FROM flows(client_id=ClientId, flow_id=FlowId) },
                query={ SELECT _value FROM foreach(row=artifacts_with_results) }) })
          LET Src(S) = SELECT * FROM if(
              condition=NOT InFlow OR (A + "/" + S) IN WithResults.Name,
              then={ SELECT * FROM source(artifact=A, source=S) })

          -- Output of the automated recon most scanners and PoCs run
          LET CannedRegex = '''^\s*[0-9]+\s*$|^\s*[A-Za-z0-9_.\\-]+\s*$|Host ?Name\s*:|OS Name\s*:|Betriebssystemname|USER INFORMATION|BENUTZERINFORMATIONEN|Windows IP Configuration|Windows-IP-Konfiguration'''
          LET HandsOnPsRegex = '''MachineKey|WebRequest|InvokeExpression|EncodedCommand|FromBase64|FormatSlash|WritableProbe|AccountChange|Reflection|KnownIOC|DownloadCradle|Encoded'''

          LET Hosts <= SELECT ClientId FROM chain(
              a={ SELECT ClientId FROM Src(S="NemesIISLogs") },
              b={ SELECT ClientId FROM Src(S="CompiledPages") },
              c={ SELECT ClientId FROM Src(S="TempFiles") },
              d={ SELECT ClientId FROM Src(S="UsnJournal") },
              e={ SELECT ClientId FROM Src(S="ProcessEvents") },
              f={ SELECT ClientId FROM Src(S="PowerShellEvents") },
              g={ SELECT ClientId FROM Src(S="AspNetErrors") },
              h={ SELECT ClientId FROM Src(S="WebShells") },
              i={ SELECT ClientId FROM Src(S="AccountsAndPersistence") },
              j={ SELECT ClientId FROM Src(S="LiveProcesses") },
              k={ SELECT ClientId FROM Src(S="Network") },
              l={ SELECT ClientId FROM Src(S="CodeGenYara") },
              m={ SELECT ClientId FROM Src(S="IISModules") })
            GROUP BY ClientId

          -- Per host counts for each piece of evidence
          LET Attempts <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="NemesIISLogs") GROUP BY ClientId })
          LET FirstAttempt <= to_dict(item={ SELECT ClientId AS _key, min(item=EventTime) AS _value
              FROM Src(S="NemesIISLogs") GROUP BY ClientId })
          LET CarrierHits <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="NemesIISLogs") WHERE CarrierOnHost AND Confidence = "High"
              GROUP BY ClientId })
          LET Compiled <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="CompiledPages") WHERE Indicators =~ "NemesIISPayload" GROUP BY ClientId })
          LET CodeGen <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="CodeGenYara") GROUP BY ClientId })
          LET AspErr <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="AspNetErrors") WHERE Indicators =~ "InjectedCode|WinSxSCarrier|PoCMarker"
              GROUP BY ClientId })
          LET Outputs <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="TempFiles") WHERE Indicator =~ "Command output|whoami output"
              GROUP BY ClientId })
          LET FirstOutput <= to_dict(item={ SELECT ClientId AS _key, min(item=Btime) AS _value
              FROM Src(S="TempFiles") WHERE Indicator =~ "Command output|whoami output"
              GROUP BY ClientId })
          LET HandsOnOutputs <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="TempFiles")
              WHERE Indicator =~ "Command output"
                AND (NOT Head =~ CannedRegex
                  OR timestamp(string=str(str=Mtime)).Unix - timestamp(string=str(str=Btime)).Unix > 600)
              GROUP BY ClientId })
          LET Tooling <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="TempFiles")
              WHERE Indicator =~ "GodPotato|Masquerading|Reported payload|XMRig|PowerShell loader|Writable folder probe|Key or credential loot|Driver in Temp"
              GROUP BY ClientId })
          LET UsnOutput <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="UsnJournal") WHERE Indicator =~ "CommandOutput" GROUP BY ClientId })
          LET UsnHandsOn <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="UsnJournal") WHERE Indicator =~ "WritableProbe|Tooling|ReportedWebShellName"
              GROUP BY ClientId })
          LET ProcExec <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="ProcessEvents")
              WHERE Confidence =~ "Medium|High" AND NOT Indicator =~ "compile|codegen|carrier"
              GROUP BY ClientId })
          LET Potato <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="ProcessEvents") WHERE Indicator =~ "potato" GROUP BY ClientId })
          LET PsPool <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="PowerShellEvents") WHERE Indicators =~ "AppPoolUser" GROUP BY ClientId })
          LET PsHandsOn <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="PowerShellEvents")
              WHERE (Indicators =~ "AppPoolUser" AND Indicators =~ HandsOnPsRegex)
                 OR (EventSource = "PowerShell/400" AND Indicators =~ "KnownIOC")
              GROUP BY ClientId })
          LET Shells <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="WebShells") WHERE Confidence = "High" GROUP BY ClientId })
          LET Persist <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="AccountsAndPersistence") WHERE Confidence = "High" GROUP BY ClientId })
          LET Modules <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="IISModules") WHERE Confidence = "High" GROUP BY ClientId })
          LET Live <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="LiveProcesses") WHERE Confidence = "High" OR W3wpDepth > 0
              GROUP BY ClientId })
          LET LivePool <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="LiveProcesses") WHERE NOT (Confidence = "High" OR W3wpDepth > 0)
              GROUP BY ClientId })
          -- What the exploit requests did, from NemesIISLogs Actions (200 / 500
          -- with a carrier on this host: the code ran)
          LET LogExec <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="NemesIISLogs")
              WHERE Confidence = "High" AND Status =~ "^(200|500|888)$"
                AND Actions =~ "CommandExec|OutputReadback"
              GROUP BY ClientId })
          LET LogHandsOn <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="NemesIISLogs")
              WHERE Confidence = "High" AND Status =~ "^(200|500|888)$"
                AND Actions =~ "KeyTheft|FileWrite|Download|InMemoryLoad|Persistence"
              GROUP BY ClientId })
          LET C2 <= to_dict(item={ SELECT ClientId AS _key, count() AS _value
              FROM Src(S="Network") GROUP BY ClientId })

          LET G(D, C) = get(item=D, field=C) || 0

          -- Rows in a flow notebook (single collection, or an imported offline
          -- collection) carry no ClientId / Fqdn: ClientId then resolves to the
          -- notebook's client. The name always comes from client_info().
          LET Rows = SELECT client_info(client_id=ClientId).os_info.fqdn AS Fqdn,
                 ClientId,
                 G(D=Attempts, C=ClientId) AS ExploitRequests,
                 get(item=FirstAttempt, field=ClientId) AS FirstAttempt,
                 G(D=CarrierHits, C=ClientId) AS CarrierOnHostRequests,
                 G(D=Compiled, C=ClientId) AS PayloadCompiled,
                 G(D=CodeGen, C=ClientId) AS CodeGenYara,
                 G(D=AspErr, C=ClientId) AS InjectedCodeErrors,
                 G(D=Outputs, C=ClientId) AS OutputFiles,
                 get(item=FirstOutput, field=ClientId) AS FirstOutput,
                 G(D=HandsOnOutputs, C=ClientId) AS NonCannedOutput,
                 G(D=Tooling, C=ClientId) AS ToolingOrProbe,
                 G(D=UsnOutput, C=ClientId) AS UsnOutput,
                 G(D=UsnHandsOn, C=ClientId) AS UsnHandsOn,
                 G(D=ProcExec, C=ClientId) + G(D=LivePool, C=ClientId) AS AppPoolProcesses,
                 G(D=LogExec, C=ClientId) AS LoggedCommandExec,
                 G(D=LogHandsOn, C=ClientId) AS LoggedHandsOn,
                 G(D=Potato, C=ClientId) AS AppPoolToSystem,
                 G(D=PsPool, C=ClientId) AS AppPoolPowerShell,
                 G(D=PsHandsOn, C=ClientId) AS HandsOnPowerShell,
                 G(D=Shells, C=ClientId) AS WebShells,
                 G(D=Persist, C=ClientId) AS Persistence,
                 G(D=Modules, C=ClientId) AS UnsignedModules,
                 G(D=Live, C=ClientId) AS LiveProcesses,
                 G(D=C2, C=ClientId) AS C2Connections
            FROM Hosts

          LET Leveled = SELECT *,
                 if(condition=WebShells OR Persistence OR UnsignedModules OR LiveProcesses
                           OR C2Connections, then=5,
                 else=if(condition=NonCannedOutput OR ToolingOrProbe OR UsnHandsOn
                           OR AppPoolToSystem OR HandsOnPowerShell OR LoggedHandsOn, then=4,
                 else=if(condition=OutputFiles OR UsnOutput OR AppPoolProcesses
                           OR AppPoolPowerShell OR LoggedCommandExec, then=3,
                 else=if(condition=PayloadCompiled OR CodeGenYara OR InjectedCodeErrors
                           OR CarrierOnHostRequests, then=2,
                 else=if(condition=ExploitRequests, then=1, else=0))))) AS Level
            FROM Rows

          SELECT Level,
                 if(condition=Level = 5, then="Active or persistent",
                 else=if(condition=Level = 4, then="Hands-on",
                 else=if(condition=Level = 3, then="Code executed",
                 else=if(condition=Level = 2, then="Reached compiler",
                 else=if(condition=Level = 1, then="Attempted", else="No NemesIIS evidence"))))) AS Stage,
                 Fqdn,
                 if(condition=Level = 5,
                    then="Contain: isolate, collect memory and triage, remove persistence, rotate machineKey and app pool / service credentials, rebuild",
                 else=if(condition=Level = 4,
                    then="Treat as a breach: scope the data and commands, follow the attacker IPs, hunt lateral movement, rotate keys and credentials",
                 else=if(condition=Level = 3,
                    then="Confirm patch and reboot time, rotate machineKey, look for new web files since FirstOutput, follow the attacker IPs",
                 else=if(condition=Level = 2,
                    then="Look for command output and new files after the compile time, confirm patch time",
                 else="Confirm patched; monitor")))) AS NextStep,
                 FirstAttempt, FirstOutput,
                 ExploitRequests, CarrierOnHostRequests, PayloadCompiled, CodeGenYara,
                 InjectedCodeErrors, OutputFiles, NonCannedOutput, ToolingOrProbe,
                 UsnOutput, UsnHandsOn, LoggedCommandExec, LoggedHandsOn,
                 AppPoolProcesses, AppPoolToSystem,
                 AppPoolPowerShell, HandsOnPowerShell, WebShells, Persistence,
                 UnsignedModules, LiveProcesses, C2Connections, ClientId
          FROM Leveled
          ORDER BY Level DESC
      - type: vql_suggestion
        name: NemesIIS attacker IPs per host (and follow-up collection)
        template: |
          /*
          # NemesIIS attacker IPs per host

          One row per host and source IP of exploit requests: request counts,
          first / last seen, status codes and how many named a carrier this host has.

          The commented query at the end collects Generic.Detection.Logs on each host
          for every IIS log line from these IPs that is NOT an exploit request (other
          pages, POSTs, new .aspx files, __VIEWSTATE posts after a key theft). Review
          the IP list, then remove the comment markers to schedule it. TargetGlob only
          covers \inetpub\logs on every drive: add custom log folders if needed.
          */
          LET A = "Windows.Detection.NemesIIS"
          LET Logs = SELECT * FROM source(artifact=A, source="NemesIISLogs")

          -- Hunt notebook rows carry ClientId; in a flow notebook ClientId is
          -- the notebook's client
          LET PerIP = SELECT ClientIP,
                 count() AS Requests,
                 min(item=EventTime) AS FirstSeen,
                 max(item=EventTime) AS LastSeen,
                 sum(item=if(condition=Status = "200", then=1, else=0)) AS Status200,
                 sum(item=if(condition=Status = "500", then=1, else=0)) AS Status500,
                 sum(item=if(condition=Status =~ "^4", then=1, else=0)) AS Status4xx,
                 sum(item=if(condition=CarrierOnHost, then=1, else=0)) AS CarrierOnHost,
                 UserAgent, ClientId
          FROM Logs
          GROUP BY ClientId, ClientIP

          SELECT client_info(client_id=ClientId).os_info.fqdn AS Fqdn, *
          FROM PerIP
          ORDER BY FirstSeen

          -- Follow the attacker IPs: non-exploit requests from them on each host
          -- LET IPs = SELECT ClientId, ClientIP FROM Logs GROUP BY ClientId, ClientIP
          -- LET PerHost = SELECT ClientId,
          --        join(sep="|", array=enumerate(items=regex_replace(
          --             source=ClientIP, re='''\.''', replace='''\.'''))) AS IPRegex
          --   FROM IPs GROUP BY ClientId
          -- SELECT ClientId, collect_client(client_id=ClientId,
          --          artifacts="Generic.Detection.Logs",
          --          env=dict(TargetGlob='''*:/inetpub/logs/**/*.log''',
          --                   SearchRegex='''\s(''' + IPRegex + ''')\s''',
          --                   WhitelistRegex='''WinSxS|aspnet_webadmin|%u20|%E2%80%9|Shared.{1,3}Sub|NEMESIIS|__NEM_''')) AS Collection
          --   FROM PerHost
      - type: vql_suggestion
        name: NemesIIS exploitation story per host
        template: |
          /*
          # NemesIIS exploitation story

          From NemesIISLogs only: per host and attacker IP, each stage in time order.
          Stage is what the request's code did (PayloadRules Actions), or how far
          it got: Carrier guess (404 / 400 naming a WinSxS folder not on this
          host), Rejected by HTTP.sys (HTTPERR), Probe (reached the compiler with a
          marker only). Status 200 / 500 means the code ran: a 500 after a
          command often still executed. InputFromRequest means the command or
          path came from a header or form field and is not in the log: look for
          it in TempFiles, PowerShellEvents, UsnJournal and process events.
          */
          LET A = "Windows.Detection.NemesIIS"
          LET Logs = SELECT * FROM source(artifact=A, source="NemesIISLogs")

          LET Staged = SELECT ClientId, ClientIP, EventTime, Status,
                 CarrierFolder, Payload, Actions,
                 if(condition=Site = "HTTPERR" AND Confidence != "High",
                    then="Rejected by HTTP.sys",
                 else=if(condition=NOT Status =~ "^(200|500|888)$",
                    then="Carrier guess",
                 else=if(condition=Actions, then=Actions, else="Probe"))) AS Stage
            FROM Logs

          LET ByStatus = SELECT ClientId, ClientIP, Stage, Status,
                 count() AS N,
                 min(item=EventTime) AS First, max(item=EventTime) AS Last,
                 enumerate(items=Payload)[0] AS Example,
                 enumerate(items=CarrierFolder)[0] AS Carrier
            FROM Staged
            GROUP BY ClientId, ClientIP, Stage, Status

          LET Stages = SELECT ClientIP, Stage,
                 min(item=First) AS First, max(item=Last) AS Last,
                 sum(item=N) AS Requests,
                 join(sep=", ", array=enumerate(items=format(format="%v x%v",
                      args=[Status || "-", N]))) AS Statuses,
                 enumerate(items=Example)[0] AS Example,
                 enumerate(items=Carrier)[0] AS Carrier,
                 ClientId
            FROM ByStatus
            GROUP BY ClientId, ClientIP, Stage

          SELECT client_info(client_id=ClientId).os_info.fqdn AS Fqdn,
                 First, Last, ClientIP, Stage, Requests, Statuses,
                 format(format="%v to %v: %v from %v, %v request(s) (%v)%v. %v",
                   args=[First, Last, Stage, ClientIP, Requests, Statuses,
                         if(condition=Stage =~ "InputFromRequest",
                            then=", input taken from the request and not logged", else=""),
                         if(condition=Stage =~ "Carrier guess|Rejected",
                            then="e.g. " + (Carrier || ""),
                            else=(Example || ""))]) AS Story,
                 Example, Carrier, ClientId
          FROM Stages
          ORDER BY First

  - name: NemesIISLogs
    query: |
      -- One combined regex to cheaply pre-select candidate lines
      -- Each pattern is wrapped in its own group. VQL regex matching is
      -- always case insensitive, so patterns carry no case flag.
      LET PreFilter <= "(?:" + join(sep=")|(?:", array=[
          BreakoutRegex, VBConstructorRegex, GuardRepairRegex, CarrierRegex,
          MarkerRegex, LoaderReadbackRegex, CookielessRegex, EncodedQuoteRegex,
          VBDirectiveRegex, PaddingRegex, SourceIPRegex]) + ")" +
          if(condition=IncludeLowFidelity,
             then="|(?:" + LongPathRegex + ''')|(?:\s/[^\s?]*\?)''', else="")

      LET FileList = SELECT OSPath, Mtime
        FROM glob(globs=AllGlobs)
        WHERE NOT IsDir AND Mtime >= DateAfter
        GROUP BY OSPath

      LET Files = SELECT OSPath, Mtime, FieldsLine(P=OSPath)[0].Line AS Header
        FROM FileList

      LET Raw = SELECT * FROM foreach(row=Files, workers=Workers, query={
          SELECT OSPath, Line, Header
          FROM parse_lines(filename=OSPath)
          WHERE Line =~ PreFilter AND NOT Line =~ "^#"
        })

      -- WinSxS carrier folders present on this host: only a request naming one
      -- of these can reach the compiler
      LET HostCarriers <= SELECT lowcase(string=Name) AS N
        FROM glob(globs=expand(path='''%SystemRoot%\WinSxS\*aspnet_webadmin_b03f5f7f11d50a3a*'''))
        WHERE IsDir

      LET Classify(Line, Stem) = Tidy(S=join(sep=",", array=[
          if(condition=Line =~ BreakoutRegex, then="BreakoutPrefix", else=""),
          if(condition=Line =~ VBConstructorRegex, then="VBConstructor", else=""),
          if(condition=Line =~ GuardRepairRegex, then="GuardRepair", else=""),
          if(condition=Line =~ VBDirectiveRegex, then="VBDirective", else=""),
          if(condition=Line =~ CarrierRegex, then="WinSxSCarrier", else=""),
          if(condition=Line =~ MarkerRegex, then="PoCMarker", else=""),
          if(condition=Line =~ LoaderReadbackRegex, then="LoaderReadback", else=""),
          if(condition=Line =~ CookielessRegex, then="Cookieless", else=""),
          if(condition=Line =~ EncodedQuoteRegex, then="EncodedQuote", else=""),
          if(condition=Line =~ SourceIPRegex, then="KnownSourceIP", else=""),
          if(condition=Line =~ PaddingRegex, then="Padding", else=""),
          if(condition=IncludeLowFidelity AND Stem =~ '''\?''', then="QuestionInPath", else=""),
          if(condition=IncludeLowFidelity AND Line =~ LongPathRegex, then="LongPath", else="")]))

      -- Fields from the file's #Fields header (HTTPERR has its own layout)
      -- Parse first, classify in a second stage: a column alias (F) is
      -- not in scope for other columns of the SELECT that defines it
      LET LineFields = SELECT OSPath, Line,
          OSPath =~ '''\\httperr[^\\]*$''' AS IsHttpErr,
          ParseLine(L=Line, H=Header,
                    E=OSPath =~ '''\\httperr[^\\]*$''') AS F
        FROM Raw

      LET Parsed = SELECT OSPath, Line, IsHttpErr, F,
          Classify(Line=Line,
                   Stem=if(condition=IsHttpErr, then="", else=F.UriStem)) AS Indicators
        FROM LineFields

      -- What the injected code does (PayloadRules) and the constructor body
      -- made readable: + and %20 to spaces, U+2028 to "; ", encoded quotes
      LET Acts(L) = SELECT Action FROM PayloadRules WHERE L =~ Regex

      LET Readable(S) = regex_replace(
          source=regex_replace(
            source=regex_replace(
              source=regex_replace(source=S, re='''\+|%20''', replace=" "),
              re='''\x{2028}|%E2%80%A8|%u2028''', replace="; "),
            re='''%E2%80%9[CD]|%u201[CD]|%22|[\x{201C}\x{201D}]''', replace='"'),
          re='''%27|%E2%80%9[89]|[\x{2018}\x{2019}]''', replace="'")

      -- Drop the response boilerplate every payload carries, then tidy the
      -- statement separators
      LET PayloadOf(L) = regex_replace(
          source=regex_replace(
            source=regex_replace(
              source=Readable(S=parse_string_with_regex(string=L,
                regex='''Shared(?:\+|\s|%20)Sub(?:\+|\s|%20)New(?P<P>.*?)End(?:\+|\s|%20)Sub''').P),
              re='''Dim r=HttpContext\.Current\.Response|r\.Headers\("X-VulTriggered"\)="True"|r\.End\b''',
              replace=""),
            re='''(\s*;\s*)+''', replace="; "),
          re='''^[;\s]+|[;\s]+$''', replace="")

      LET Results = SELECT
          timestamp(string=F.Date + "T" + F.Time + "Z") AS EventTime,
          lowcase(string=parse_string_with_regex(string=Line,
              regex="WinSxS/(?P<C>[^/ ]+)/").C || "") IN HostCarriers.N AS CarrierOnHost,
          -- 404 / 400 with a carrier this host does not have: a failed attempt.
          -- HTTPERR rows rejected by HTTP.sys never reached ASP.NET.
          if(condition=Indicators =~ "BreakoutPrefix|VBConstructor|GuardRepair|WinSxSCarrier|PoCMarker|VBDirective"
                 AND (NOT IsHttpErr OR F.Reason =~ HttpErrReachedAppRegex)
                 AND (F.Status =~ "^(200|500|888)$"
                   OR lowcase(string=parse_string_with_regex(string=Line,
                        regex="WinSxS/(?P<C>[^/ ]+)/").C || "") IN HostCarriers.N
                   OR NOT Indicators =~ "WinSxSCarrier"),
             then="High",
             else=if(condition=Indicators =~ "BreakoutPrefix|VBConstructor|GuardRepair|WinSxSCarrier|PoCMarker|VBDirective|LoaderReadback|EncodedQuote|KnownSourceIP",
                     then="Medium", else="Low")) AS Confidence,
          Indicators,
          join(sep=",", array=Acts(L=Line).Action) AS Actions,
          PayloadOf(L=Line) AS Payload,
          F.ClientIP AS ClientIP,
          F.Method AS Method,
          F.Status AS Status,
          F.SubStatus AS SubStatus,
          F.Win32Status AS Win32Status,
          F.UriStem AS UriStem,
          F.UriQuery AS UriQuery,
          F.UserAgent AS UserAgent,
          F.UserAgent = "-" AS NoUserAgent,
          F.Referer AS Referer,
          F.Username AS Username,
          F.ServerIP AS ServerIP,
          F.Port AS Port,
          if(condition=IsHttpErr, then="HTTPERR",
             else=parse_string_with_regex(string=str(str=OSPath),
                    regex="(?P<S>W3SVC[0-9]+)").S) AS Site,
          F.Reason AS HttpErrReason,
          parse_string_with_regex(string=Line,
              regex="WinSxS/(?P<C>[^/ ]+)/").C AS CarrierFolder,
          F.Status != "404" AS Not404,
          len(list=F.UriStem) AS UriStemLength,
          F.TimeTaken AS TimeTaken,
          F.ScBytes AS ScBytes,
          F.CsBytes AS CsBytes,
          F.XForwardedFor AS XForwardedFor,
          Line,
          OSPath
        FROM Parsed
        WHERE Indicators

      -- Copies of a log (e.g. a responder copy of the log folder) repeat
      -- the same line: one row per distinct line, LogFiles lists every file
      -- (and repeat) it was seen in
      LET Deduped = SELECT *, count() AS Seen,
             enumerate(items=str(str=OSPath)) AS LogFiles
        FROM Results
        WHERE NOT EventTime OR EventTime >= DateAfter
        GROUP BY Line

      SELECT * FROM Deduped ORDER BY EventTime

  - name: CodeGenYara
    query: |
      LET Targets = SELECT OSPath, Size, Mtime, Btime
        FROM glob(globs=CodeGenGlobList)
        WHERE NOT IsDir
          AND Name =~ CodeGenFileRegex
          AND Size < 5242880
          AND (Mtime >= DateAfter OR Btime >= DateAfter)

      SELECT * FROM foreach(row=Targets, query={
          SELECT Rule,
                 Meta.description AS Description,
                 OSPath, Size, Mtime, Btime,
                 String.Name AS HitName,
                 String.Offset AS HitOffset,
                 hash(path=OSPath).SHA256 AS SHA256
          FROM yara(files=OSPath, rules=YaraRule, number=1)
        })

  - name: CompiledPages
    query: |
      -- Read the IIS application map once for this source
      LET AppMapCache <= SELECT * FROM AppMap

      LET CompiledFiles = SELECT OSPath, Btime, Mtime, Ctime
        FROM glob(globs=CodeGenGlobList)
        WHERE NOT IsDir AND Name =~ '\.compiled$'
        GROUP BY OSPath

      LET Deps(D) = SELECT Dep
        FROM parse_records_with_regex(accessor="data", file=D,
          regex='''<filedep\s+name="(?P<Dep>[^"]+)"''')

      -- Candidate source file for a virtual path, from the IIS application map
      LET SourceFor(VP) = SELECT PhysicalPath + regex_replace(
            source=if(condition=AppPath = "/", then=VP,
                      else=regex_replace(source=VP, re="^" + AppPath, replace="")),
            re="/", replace="\\") AS Candidate
        FROM AppMapCache
        WHERE PhysicalPath AND VP
          AND (AppPath = "/" OR VP =~ "^" + AppPath + "(/|$)")

      LET FoundSource(VP) = SELECT * FROM foreach(row=SourceFor(VP=VP), query={
          SELECT OSPath FROM StatOf(P=Candidate) })

      LET Parsed = SELECT * FROM foreach(row=CompiledFiles, query={
          SELECT OSPath, Btime, Mtime, Ctime,
                 read_file(filename=OSPath, length=65536) AS Data
          FROM scope() })

      LET Fields = SELECT OSPath, Btime, Mtime, Ctime, Data,
          parse_string_with_regex(string=Data, regex=[
            '''virtualPath="(?P<VirtualPath>[^"]*)"''',
            '''\sassembly="(?P<Assembly>[^"]*)"''',
            '''\stype="(?P<Type>[^"]*)"''',
            '''resultType="(?P<ResultType>[^"]*)"''']) AS X,
          parse_string_with_regex(string=str(str=OSPath),
            regex='''Temporary ASP\.NET Files\\(?P<App>[^\\]+)\\''').App AS AppFolder,
          Data =~ CompiledPayloadRegex AS Payload
        FROM Parsed

      LET Enriched = SELECT *,
          if(condition=X.Assembly,
             then=StatOf(P=DirOf(P=OSPath) + X.Assembly + ".dll")[0]) AS Asm,
          SourceFor(VP=X.VirtualPath)[0].Candidate AS SourceCandidate,
          if(condition=NOT Payload,
             then=FoundSource(VP=X.VirtualPath)[0].OSPath) AS SourcePath
        FROM Fields

      LET Rows = SELECT Btime AS CompileTime, Mtime, Ctime,
          Tidy(S=join(sep=",", array=[
            if(condition=Payload, then="NemesIISPayload", else=""),
            if(condition=SourceCandidate AND NOT SourcePath AND NOT Payload
                 AND Btime >= DateAfter,
               then="SourceMissing", else=""),
            if(condition=X.Assembly AND NOT Asm AND Btime >= DateAfter,
               then="AssemblyMissing", else=""),
            if(condition=Btime >= DateAfter, then="CompiledAfterDate", else="")])) AS Indicators,
          AppFolder,
          X.VirtualPath AS VirtualPath,
          X.Type AS PageType,
          X.ResultType AS ResultType,
          join(sep=",", array=Deps(D=Data).Dep) AS FileDeps,
          SourcePath, SourceCandidate,
          X.Assembly AS Assembly,
          Asm.OSPath AS AssemblyPath,
          Asm.Btime AS AssemblyBtime,
          Asm.Mtime AS AssemblyMtime,
          OSPath
        FROM Enriched

      SELECT CompileTime,
             if(condition=Indicators =~ "NemesIISPayload", then="High",
             else=if(condition=Indicators =~ "SourceMissing", then="Medium",
                     else="Low")) AS Confidence,
             *
      FROM Rows
      WHERE Indicators
      ORDER BY CompileTime

  - name: WebShells
    query: |
      LET WebShellGlobs <= SELECT * FROM chain(
          a={ SELECT PhysicalPath + '\\**' AS G FROM AppMap
              WHERE PhysicalPath GROUP BY PhysicalPath },
          b={ SELECT DeviceID + '\\inetpub\\**' AS G FROM Drives
              WHERE SearchAllDrives },
          c={ SELECT _value AS G
              FROM foreach(row=split(string=expand(path=WebShellExtraGlobs), sep_string=","))
              WHERE _value })

      -- Server side scripts and configs (YARA), plus bin\*.dll and App_Code
      -- sources (WebCodeRegex)
      LET WebFiles = SELECT OSPath, Name, Size, Btime, Mtime, Ctime, Atime,
          Name =~ '''\.dll$''' AS IsDll
        FROM glob(globs=WebShellGlobs.G)
        WHERE NOT IsDir
          AND (Name =~ WebShellFileRegex OR OSPath =~ WebCodeRegex)
          AND Size < WebShellMaxSize
          AND NOT OSPath =~ WebShellExcludeRegex
        GROUP BY OSPath

      LET ScanFile(P) = SELECT Rule, Meta.description AS Description
        FROM yara(files=P, rules=WebShellYara, number=1)

      -- Assemblies that run at application start or register an HTTP module:
      -- a bin DLL can do this without any web.config change
      LET ScanDll(P) = SELECT Rule FROM yara(files=P, rules=BinDllYara, number=1)

      -- $STANDARD_INFORMATION times read through the NTFS parser (best effort)
      LET NtfsTimes(P) = SELECT Btime, Mtime, Ctime AS MftChanged, Atime, Data
        FROM stat(filename=P, accessor="ntfs")

      LET Checked <= SELECT *,
          if(condition=NOT IsDll, then=ScanFile(P=OSPath)[0]) AS Hit,
          Name =~ KnownWebShellNameRegex AS KnownName,
          Btime >= DateAfter OR Mtime >= DateAfter AS RecentAny
        FROM WebFiles

      -- Detections: a YARA hit or a reported web shell name, any date
      LET Detections = SELECT Btime,
             if(condition=Hit, then="High", else="Medium") AS Confidence,
             Tidy(S=join(sep=",", array=[
               if(condition=Hit, then="YARA:" + Hit.Rule, else=""),
               if(condition=KnownName, then="ReportedWebShellName", else=""),
               if(condition=RecentAny, then="CreatedOrModifiedAfterDate", else="")])) AS Indicators,
             Hit.Description AS Description,
             OSPath, Size, Mtime, Ctime, Atime,
             NtfsTimes(P=OSPath)[0] AS NTFS,
             hash(path=OSPath).SHA256 AS SHA256,
             if(condition=UploadWebShellHits, then=upload(file=OSPath)) AS Upload
        FROM Checked
        WHERE Hit OR KnownName

      -- Date only: scripts, bin DLLs and App_Code sources created or modified
      -- after DateAfter (RecentFileRegex, configs excluded by default).
      -- ChangeTime is the creation time if recent, else the modification time.
      LET DateCandidates = SELECT *,
          if(condition=IsDll, then=authenticode(filename=OSPath).Trusted) AS Trust
        FROM Checked
        WHERE ReportRecentWebFiles AND RecentAny AND NOT Hit AND NOT KnownName
          AND Name =~ RecentFileRegex

      -- Signed DLLs (Microsoft products, vendor and NuGet libraries) are
      -- skipped unless IncludeSignedDlls. Unsigned is normal for site code.
      LET DateOnly <= SELECT *,
          if(condition=Btime >= DateAfter, then=Btime, else=Mtime) AS ChangeTime,
          int(int=if(condition=Btime >= DateAfter, then=Btime, else=Mtime).Unix
              / BulkChangeWindowSec) AS Bucket,
          Btime < DateAfter AS ModifiedInPlace,
          if(condition=IsDll, then=ScanDll(P=OSPath)[0].Rule) AS SelfRegistering
        FROM DateCandidates
        WHERE IncludeSignedDlls OR NOT Trust = "trusted"

      -- Deployments and updates write many files together: one row per window
      LET BucketDirs = SELECT Bucket, DirOf(P=OSPath) AS Dir, count() AS Files,
          min(item=ChangeTime.Unix) AS First, max(item=ChangeTime.Unix) AS Last,
          sum(item=if(condition=IsDll, then=1, else=0)) AS Dlls,
          sum(item=if(condition=SelfRegistering, then=1, else=0)) AS SelfReg
        FROM DateOnly GROUP BY Bucket, Dir

      LET Buckets <= SELECT Bucket, sum(item=Files) AS N,
          min(item=First) AS First, max(item=Last) AS Last,
          sum(item=Dlls) AS Dlls, sum(item=SelfReg) AS SelfReg,
          enumerate(items=Dir) AS Dirs
        FROM BucketDirs GROUP BY Bucket

      LET BulkBuckets <= SELECT * FROM Buckets WHERE N >= BulkChangeCount

      LET BulkRows = SELECT timestamp(epoch=First) AS Btime,
             "Low" AS Confidence,
             "BulkChange" AS Indicators,
             format(format="%v web files created or modified together (deployment or update), %v DLLs, %v self-registering; folders: %v",
                    args=[N, Dlls, SelfReg, join(sep="; ", array=Dirs[:5])]) AS Description,
             Dirs[0] AS OSPath, NULL AS Size, timestamp(epoch=Last) AS Mtime,
             NULL AS Ctime, NULL AS Atime, NULL AS NTFS, NULL AS SHA256, NULL AS Upload
        FROM BulkBuckets

      -- Files changed on their own. A new bin DLL that runs at start or
      -- registers an HTTP module is Medium.
      LET SingleRows = SELECT Btime,
             if(condition=SelfRegistering, then="Medium", else="Low") AS Confidence,
             Tidy(S=join(sep=",", array=["CreatedOrModifiedAfterDate",
               if(condition=ModifiedInPlace, then="ModifiedInPlace", else=""),
               if(condition=IsDll, then="BinDll", else=""),
               if(condition=Trust = "trusted", then="Signed", else=""),
               if(condition=OSPath =~ '''\\App_Code\\''', then="AppCode", else=""),
               if(condition=SelfRegistering, then="SelfRegisteringDll", else="")])) AS Indicators,
             if(condition=SelfRegistering,
                then="Assembly runs at application start or registers an HTTP module itself (PreApplicationStartMethod / DynamicModuleUtility)") AS Description,
             OSPath, Size, Mtime, Ctime, Atime,
             if(condition=SelfRegistering, then=NtfsTimes(P=OSPath)[0]) AS NTFS,
             hash(path=OSPath).SHA256 AS SHA256,
             if(condition=UploadWebShellHits AND SelfRegistering,
                then=upload(file=OSPath)) AS Upload
        FROM DateOnly
        WHERE NOT Bucket IN BulkBuckets.Bucket

      SELECT * FROM chain(a=Detections, b=SingleRows, c=BulkRows)
      ORDER BY Btime

  - name: TempFiles
    query: |
      LET Found = SELECT OSPath, Name, Size, Mtime, Btime,
             if(condition=Name =~ '''\.(txt|tmp|bat|ps1|log)$|^[oe]$''',
                then=read_file(filename=OSPath, length=4096)) AS Head
        FROM glob(globs=split(string=expand(path=TempGlobs), sep_string=","))
        WHERE NOT IsDir
          AND Name =~ TempFileRegex
          AND (Mtime >= DateAfter OR Btime >= DateAfter)

      -- `> %TEMP%\o 2> %TEMP%\e` creates both files together
      LET SiblingOf(P, N) = SELECT OSPath FROM StatOf(
          P=DirOf(P=P) + if(condition=N =~ '''^o$''', then="e", else="o"))

      LET Rows = SELECT *,
             Head =~ MarkerRegex OR Head =~ CommandLineRegex AS MarkerInContent,
             Name =~ '''^[oe]$''' AND SiblingOf(P=OSPath, N=Name)[0].OSPath AS OEPair,
             Head =~ '''^#< CLIXML|^[A-Za-z0-9+/=\r\n]{40,}$''' AS EncodedOrPsOutput
        FROM Found

      SELECT OSPath, Size, Mtime, Btime,
             if(condition=Name =~ '''^(o_[a-z0-9]{6}\.txt|[oe]|nmx_[0-9a-f]{8}\.txt|nem_[0-9a-f]{8}\.txt|nms\d+\.txt)$''',
                then="Command output",
             else=if(condition=Name =~ '''^zz_probe\.txt$''', then="Writable folder probe",
             else=if(condition=Name =~ '''^KB\d+\.tmp$''', then="whoami output (KB*.tmp)",
             else=if(condition=Name =~ '''^gp\.exe$''', then="GodPotato",
             else=if(condition=Name =~ '''^(svchost|conhost)\.exe$''', then="Masquerading binary in Temp",
             else=if(condition=Name =~ '''^((iis2|finalnimagent)\.exe|ps_[0-9a-f]{8}\.dat|(biont|hwa)_status\.log|config_oegzvp\.tmp)$''', then="Reported payload",
             else=if(condition=Name =~ '''^(nm-helper|chrome-\d+)\.exe$''', then="XMRig",
             else=if(condition=Name =~ '''^(install|nc|p|nemesis_collect)\.ps1$''', then="PowerShell loader",
             else=if(condition=Name =~ '''^nemesis_part_\d+\.txt$''', then="Key or credential loot",
             else=if(condition=Name =~ '''\.sys$''', then="Driver in Temp",
             else="Batch file in Temp (review)")))))))))) AS Indicator,
             MarkerInContent, OEPair, EncodedOrPsOutput,
             if(condition=Name =~ '''\.bat$''', then="Low",
             else=if(condition=Name =~ '''\.sys$''' OR (Name =~ '''^[oe]$'''
                       AND NOT (MarkerInContent OR OEPair OR EncodedOrPsOutput)),
                     then="Medium", else="High")) AS Confidence,
             hash(path=OSPath).SHA256 AS SHA256,
             Head
      FROM Rows

  - name: ProcessEvents
    query: |
      -- Custom app pool identities (processModel userName), lower case.
      -- Built-in identities are IIS APPPOOL\<pool> (SID S-1-5-82-*).
      LET PoolAccounts <= SELECT lowcase(string=U) AS U
        FROM parse_records_with_regex(accessor="data", file=AppHostText,
             regex='''<processModel[^>]*?userName="(?P<U>[^"]+)"''')
        WHERE U
        GROUP BY U

      LET IsPoolUser(U) = str(str=U) =~ '''^IIS APPPOOL\\'''
          OR lowcase(string=str(str=U)) IN PoolAccounts.U

      -- Sysmon 1: anything started by w3wp, running as an app pool (any
      -- depth: descendants inherit the account), started by an app pool, or
      -- with an IOC in its own or its parent's command line
      LET Sysmon = SELECT * FROM foreach(
        row={ SELECT OSPath FROM glob(globs=expand(path=SysmonEvtxGlob)) },
        query={
          SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
                 System.Computer AS Computer,
                 "Sysmon/1" AS EventSource,
                 EventData.ProcessGuid AS ProcessGuid,
                 EventData.ParentProcessGuid AS ParentProcessGuid,
                 EventData.ParentImage AS ParentImage,
                 EventData.Image AS Image,
                 EventData.CommandLine AS CommandLine,
                 EventData.ParentCommandLine AS ParentCommandLine,
                 EventData.User AS User,
                 EventData.ParentUser AS ParentUser,
                 EventData.LogonId AS LogonId,
                 "" AS SubjectUserSid, "" AS TargetUserSid, "" AS ObjectName,
                 OSPath
          FROM parse_evtx(filename=OSPath)
          WHERE System.EventID.Value = 1
            AND timestamp(epoch=System.TimeCreated.SystemTime) >= DateAfter
            AND NOT EventData.Image =~ ParentRegex
            AND (EventData.ParentImage =~ ParentRegex
              OR IsPoolUser(U=EventData.User)
              OR IsPoolUser(U=EventData.ParentUser)
              OR EventData.CommandLine =~ CommandLineRegex
              OR EventData.ParentCommandLine =~ CommandLineRegex)
        })

      -- Security 4688: Subject = the account that created the process (the
      -- parent's), Target = the new process's account when it differs.
      -- 4663: carrier reads and codegen writes (needs SACLs).
      LET Security = SELECT * FROM foreach(
        row={ SELECT OSPath FROM glob(globs=expand(path=SecurityEvtxGlob)) },
        query={
          SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
                 System.Computer AS Computer,
                 "Security/" + str(str=System.EventID.Value) AS EventSource,
                 "" AS ProcessGuid, "" AS ParentProcessGuid,
                 if(condition=System.EventID.Value = 4688,
                    then=EventData.ParentProcessName,
                    else=EventData.ProcessName) AS ParentImage,
                 EventData.NewProcessName AS Image,
                 EventData.CommandLine AS CommandLine,
                 "" AS ParentCommandLine,
                 if(condition=EventData.TargetUserSid
                      AND NOT EventData.TargetUserSid = "S-1-0-0",
                    then=format(format='''%v\%v''',
                           args=[EventData.TargetDomainName, EventData.TargetUserName]),
                    else=format(format='''%v\%v''',
                           args=[EventData.SubjectDomainName, EventData.SubjectUserName])) AS User,
                 format(format='''%v\%v''',
                        args=[EventData.SubjectDomainName, EventData.SubjectUserName]) AS ParentUser,
                 EventData.SubjectLogonId AS LogonId,
                 EventData.SubjectUserSid AS SubjectUserSid,
                 EventData.TargetUserSid AS TargetUserSid,
                 EventData.ObjectName AS ObjectName,
                 OSPath
          FROM parse_evtx(filename=OSPath)
          WHERE timestamp(epoch=System.TimeCreated.SystemTime) >= DateAfter
            AND ((System.EventID.Value = 4688
                  AND NOT EventData.NewProcessName =~ ParentRegex
                  AND (EventData.ParentProcessName =~ ParentRegex
                    OR EventData.SubjectUserSid =~ AppPoolSidRegex
                    OR IsPoolUser(U=format(format='''%v\%v''',
                         args=[EventData.SubjectDomainName, EventData.SubjectUserName]))
                    OR EventData.CommandLine =~ CommandLineRegex))
              OR (System.EventID.Value = 4663
                  AND ((EventData.ProcessName =~ ParentRegex
                        AND EventData.ObjectName =~ '\\\\WinSxS\\\\[^\\\\]*aspnet_webadmin[^\\\\]*\\\\default\\.aspx$'
                        AND EventData.AccessList =~ '%%4416')
                    OR (EventData.ProcessName =~ '\\\\(vbc|w3wp)\\.exe$'
                        AND EventData.ObjectName =~ 'Temporary ASP\\.NET Files\\\\.+(App_Web_[^\\\\]*\\.dll|\\.vb|\\.cmdline|\\.rsp)$'
                        AND EventData.AccessList =~ '%%441[78]'))))
        })

      -- Materialised once: both the compile list and the results read it
      LET Events <= SELECT * FROM if(condition=ProcessEventLogs,
          then={ SELECT * FROM chain(a=Sysmon, b=Security) })

      -- w3wp compiles: NemesIIS requests compile (vbc / csc) before the
      -- injected code runs, so a process soon after a compile is notable
      LET Compiles <= SELECT EventTime FROM Events
        WHERE ParentImage =~ ParentRegex AND Image =~ CompilerRegex

      LET CompileBefore(T) = SELECT EventTime FROM Compiles
        WHERE EventTime.Unix <= T.Unix
          AND EventTime.Unix >= T.Unix - CompileWindowSec
        ORDER BY EventTime DESC
        LIMIT 1

      LET Classified = SELECT *,
             CommandLine =~ CommandLineRegex
               OR ParentCommandLine =~ CommandLineRegex AS KnownIOC,
             Image =~ CompilerRegex
               AND CommandLine =~ CompilerOddCharRegex AS CompilerInjection,
             (IsPoolUser(U=ParentUser) OR SubjectUserSid =~ AppPoolSidRegex)
               AND (User =~ SystemUserRegex OR TargetUserSid = "S-1-5-18") AS AppPoolToSystem,
             ParentImage =~ ParentRegex AS W3wpChild,
             IsPoolUser(U=User) OR IsPoolUser(U=ParentUser)
               OR SubjectUserSid =~ AppPoolSidRegex AS AppPoolProcess,
             CompileBefore(T=EventTime)[0].EventTime AS PrecedingCompile,
             Image =~ DropPathRegex AS FromDropPath
        FROM Events

      -- VB compiles by w3wp are rare outside VB sites: kept as Low
      LET Kept = SELECT * FROM Classified
        WHERE EventSource = "Security/4663"
           OR KnownIOC OR AppPoolToSystem OR CompilerInjection
           OR (W3wpChild AND Image =~ '''\\vbc\.exe$''')
           OR ((W3wpChild OR AppPoolProcess)
               AND NOT (Image =~ BenignChildRegex AND NOT Image =~ WritablePathRegex))

      SELECT EventTime, Computer, EventSource,
             if(condition=EventSource = "Security/4663",
                then=if(condition=ObjectName =~ 'aspnet_webadmin',
                        then="WinSxS carrier read by w3wp",
                        else="ASP.NET codegen write"),
             else=if(condition=KnownIOC,
                     then=if(condition=CommandLine =~ CommandLineRegex,
                             then="Known command line",
                             else="Started by a known command line"),
             else=if(condition=AppPoolToSystem,
                     then="App pool account started a SYSTEM process (potato)",
             else=if(condition=FromDropPath AND (W3wpChild OR AppPoolProcess),
                     then="App pool process from a writable folder",
             else=if(condition=CompilerInjection,
                     then="Compiler command line with injection characters",
             else=if(condition=Image =~ CompilerRegex,
                     then="w3wp -> vbc compile",
             else=if(condition=PrecedingCompile,
                     then="Process within CompileWindowSec of a w3wp compile",
             else=if(condition=W3wpChild,
                     then="w3wp child process",
                     else="Process running as an app pool account")))))))) AS Indicator,
             if(condition=(EventSource = "Security/4663" AND ObjectName =~ 'aspnet_webadmin')
                  OR KnownIOC OR AppPoolToSystem OR CompilerInjection
                  OR (FromDropPath AND (W3wpChild OR AppPoolProcess))
                  OR (PrecedingCompile AND NOT Image =~ CompilerRegex
                      AND NOT EventSource = "Security/4663"),
                then="High",
             else=if(condition=EventSource = "Security/4663"
                       OR Image =~ CompilerRegex,
                     then="Low", else="Medium")) AS Confidence,
             PrecedingCompile,
             ParentImage, Image, CommandLine, ParentCommandLine,
             User, ParentUser, SubjectUserSid, TargetUserSid, LogonId,
             ProcessGuid, ParentProcessGuid, ObjectName, OSPath
      FROM Kept
      ORDER BY EventTime

  - name: LiveProcesses
    query: |
      LET PoolAccounts <= SELECT lowcase(string=U) AS U
        FROM parse_records_with_regex(accessor="data", file=AppHostText,
             regex='''<processModel[^>]*?userName="(?P<U>[^"]+)"''')
        WHERE U
        GROUP BY U

      LET IsPoolUser(U) = str(str=U) =~ '''^IIS APPPOOL\\'''
          OR lowcase(string=str(str=U)) IN PoolAccounts.U

      LET Procs <= SELECT Pid, Ppid, Name, Exe, CommandLine, Username, CreateTime
        FROM pslist()

      -- Up to four levels below w3wp
      LET W3 <= SELECT Pid FROM Procs WHERE Name =~ '''^w3wp\.exe$'''
      LET D1 <= SELECT Pid FROM Procs WHERE Ppid IN W3.Pid
      LET D2 <= SELECT Pid FROM Procs WHERE Ppid IN D1.Pid
      LET D3 <= SELECT Pid FROM Procs WHERE Ppid IN D2.Pid

      -- Parent, only if it started before the child (PID reuse)
      LET ParentOf(P, C) = SELECT Name, CommandLine, Username FROM Procs
        WHERE Pid = P AND CreateTime <= C
        LIMIT 1

      LET ToolRegex = '''\\Windows\\Temp\\(svchost|conhost|gp|iis2|finalnimagent|nm-helper)\.exe$'''

      LET Rows = SELECT *,
             ParentOf(P=Ppid, C=CreateTime)[0] AS Parent,
             if(condition=Ppid IN W3.Pid, then=1,
             else=if(condition=Ppid IN D1.Pid, then=2,
             else=if(condition=Ppid IN D2.Pid, then=3,
             else=if(condition=Ppid IN D3.Pid, then=4, else=0)))) AS W3wpDepth
        FROM Procs
        WHERE NOT Name =~ '''^w3wp\.exe$'''

      LET Classified = SELECT *,
             CommandLine =~ CommandLineRegex
               OR Parent.CommandLine =~ CommandLineRegex AS KnownIOC,
             Exe =~ ToolRegex AS KnownTool,
             IsPoolUser(U=Parent.Username)
               AND Username =~ SystemUserRegex AS AppPoolToSystem,
             IsPoolUser(U=Username) AS AppPoolProcess,
             Exe =~ DropPathRegex AS FromDropPath,
             (Exe =~ BenignChildRegex OR (NOT Exe AND Name =~ BenignChildRegex))
               AND NOT Exe =~ WritablePathRegex AS Benign
        FROM Rows

      SELECT Pid, Ppid, Name, Exe, CommandLine, Username, CreateTime,
             if(condition=KnownIOC, then="Known command line",
             else=if(condition=KnownTool, then="Reported tool in Windows Temp",
             else=if(condition=AppPoolToSystem,
                     then="App pool account started a SYSTEM process (potato)",
             else=if(condition=FromDropPath AND (W3wpDepth > 0 OR AppPoolProcess),
                     then="App pool process from a writable folder",
             else=if(condition=W3wpDepth > 0, then="Descendant of w3wp",
                     else="Process running as an app pool account"))))) AS Indicator,
             if(condition=KnownIOC OR KnownTool OR AppPoolToSystem
                  OR (FromDropPath AND (W3wpDepth > 0 OR AppPoolProcess)),
                then="High", else="Medium") AS Confidence,
             W3wpDepth,
             Parent.Name AS ParentName,
             Parent.CommandLine AS ParentCommandLine,
             Parent.Username AS ParentUser,
             hash(path=Exe).SHA256 AS SHA256
      FROM Classified
      WHERE KnownIOC OR KnownTool OR AppPoolToSystem
         OR ((W3wpDepth > 0 OR AppPoolProcess) AND NOT Benign)

  - name: Network
    query: |
      LET Procs <= SELECT Pid AS ProcPid, Name, CommandLine FROM pslist()

      SELECT Pid,
             { SELECT Name FROM Procs WHERE ProcPid = Pid LIMIT 1 } AS Name,
             { SELECT CommandLine FROM Procs WHERE ProcPid = Pid LIMIT 1 } AS CommandLine,
             Laddr.IP AS LocalIP, Laddr.Port AS LocalPort,
             Raddr.IP AS RemoteIP, Raddr.Port AS RemotePort,
             Status, TypeString AS Type
      FROM netstat()
      WHERE Raddr.IP =~ C2IPRegex

  - name: PowerShellEvents
    query: |
      LET Files = SELECT OSPath
        FROM glob(globs=split(string=expand(path=PowerShellEvtxGlobs), sep_string=","))

      -- Windows PowerShell 400 (engine start): HostApplication is the full
      -- command line. On by default; no user SID.
      LET Classic = SELECT * FROM foreach(
        row={ SELECT OSPath FROM Files WHERE OSPath =~ '''Windows PowerShell\.evtx$''' },
        query={
          SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
                 System.Computer AS Computer,
                 "PowerShell/400" AS EventSource,
                 System.Security.UserID AS UserSid,
                 parse_string_with_regex(
                   string=join(array=EventData.Data, sep=" | "),
                   regex='''HostApplication=(?P<H>[^\r\n]*)''').H AS Text,
                 "" AS ScriptBlockId, "" AS ScriptPath, "" AS Part,
                 OSPath
          FROM parse_evtx(filename=OSPath)
          WHERE System.EventID.Value = 400
            AND timestamp(epoch=System.TimeCreated.SystemTime) >= DateAfter
        })

      -- PowerShell Operational 4104 (script blocks), Windows PowerShell and
      -- PowerShell 7. UserSid S-1-5-82-* = run by an app pool.
      LET Operational = SELECT * FROM foreach(
        row={ SELECT OSPath FROM Files WHERE NOT OSPath =~ '''Windows PowerShell\.evtx$''' },
        query={
          SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
                 System.Computer AS Computer,
                 "PowerShell/4104" AS EventSource,
                 System.Security.UserID AS UserSid,
                 EventData.ScriptBlockText AS Text,
                 EventData.ScriptBlockId AS ScriptBlockId,
                 EventData.Path AS ScriptPath,
                 format(format="%v/%v",
                        args=[EventData.MessageNumber, EventData.MessageTotal]) AS Part,
                 OSPath
          FROM parse_evtx(filename=OSPath)
          WHERE System.EventID.Value = 4104
            AND timestamp(epoch=System.TimeCreated.SystemTime) >= DateAfter
        })

      -- -e / -ec / -enc / -EncodedCommand (not -ExecutionPolicy)
      LET EncRegex = '''\s-e(c|n[a-z]*)?\s+(?P<B>[A-Za-z0-9+/=]{16,})'''
      LET Decode(S) = if(condition=S =~ EncRegex,
          then=utf16(string=base64decode(
                 string=parse_string_with_regex(string=S, regex=EncRegex).B)),
          else="")

      LET Rows = SELECT *, Decode(S=Text) AS Decoded
        FROM chain(a=Classic, b=Operational)

      -- Every PowerShellRules row that matches, with the text it matched
      -- (wrapping the rule in a named group returns the first match)
      LET RuleHits(S) = SELECT Rule,
             parse_string_with_regex(string=S,
               regex="(?P<M>" + Regex + ")").M AS Match
        FROM PowerShellRules
        WHERE S =~ Regex

      LET Scored = SELECT EventTime, Computer, EventSource, UserSid,
             UserSid =~ AppPoolSidRegex AS AppPoolUser,
             format(format="%v | %v", args=[Text || "", Decoded || ""]) AS S,
             Text, Decoded, ScriptBlockId, Part, ScriptPath, OSPath
        FROM Rows

      LET Matched = SELECT *,
             parse_string_with_regex(string=S,
               regex="(?P<M>" + CommandLineRegex + ")").M AS IOCMatch,
             RuleHits(S=S) AS Matches
        FROM Scored

      LET Summarised = SELECT *,
             join(array=Matches.Rule, sep=",") AS MatchedRules
        FROM Matched

      SELECT EventTime,
             if(condition=IOCMatch OR (AppPoolUser AND MatchedRules), then="High",
             else=if(condition=AppPoolUser OR MatchedRules =~ "MachineKey",
                     then="Medium", else="Low")) AS Confidence,
             Tidy(S=join(sep=",", array=[
               if(condition=IOCMatch, then="KnownIOC", else=""),
               MatchedRules,
               if(condition=AppPoolUser, then="AppPoolUser", else="")])) AS Indicators,
             IOCMatch, Matches,
             EventSource, UserSid, Text, Decoded,
             ScriptBlockId, Part, ScriptPath, Computer, OSPath
      FROM Summarised
      WHERE IOCMatch OR AppPoolUser
         OR (MatchedRules AND (IncludeLowFidelity OR MatchedRules =~ "MachineKey"))
      ORDER BY EventTime

  - name: UsnJournal
    query: |
      -- Built-in USN parser per fixed drive. AllDrives would also parse every
      -- Volume Shadow Copy (slow, and duplicate rows); UsnIncludeVSS turns
      -- that back on for older journal history. UsnPathRegex holds the OR
      -- branches, so this also finds files that were already deleted.
      LET Raw = SELECT * FROM if(condition=UsnIncludeVSS,
          then={
            SELECT * FROM Artifact.Windows.Forensics.Usn(
              AllDrives=TRUE, DateAfter=DateAfter, PathRegex=UsnPathRegex)
          },
          else={
            SELECT * FROM foreach(row=Drives, query={
              SELECT * FROM Artifact.Windows.Forensics.Usn(
                Device=format(format='''%v\''', args=DeviceID),
                DateAfter=DateAfter, PathRegex=UsnPathRegex)
            })
          })
        WHERE NOT OSPath =~ WebShellExcludeRegex

      LET Classified = SELECT Timestamp, OSPath, Filename, MFTId, Sequence,
             join(array=Reason, sep="|") AS Reasons,
             if(condition=Filename =~ '''^zz_probe\.txt$''', then="WritableProbe",
             else=if(condition=Filename =~ '''^(o_[a-z0-9]{6}\.txt|[oe]|KB[0-9]+\.tmp|nmx_[0-9a-f]{8}\.txt|nem_[0-9a-f]{8}\.txt|nms[0-9]+\.txt)$''',
                     then="CommandOutput",
             else=if(condition=Filename =~ KnownWebShellNameRegex,
                     then="ReportedWebShellName",
             else=if(condition=Filename =~ '''^((gp|iis2|finalnimagent|nm-helper|svchost|conhost|chrome-[0-9]+)\.exe|(install|nc|nemesis_collect)\.ps1|nemesis_part_[0-9]+\.txt|ps_[0-9a-f]{8}\.dat|(biont|hwa)_status\.log|config_oegzvp\.tmp|MicrosoftEdgeUpdate\.cmd|[0-9a-f]{8}_svc\.cmd|marker\.txt|project\.xml|(SmadHook(32|64)c|WINMM|WDSCLIENTAPI)\.dll)$''',
                     then="Tooling",
             else=if(condition=OSPath =~ '''Temporary ASP\.NET Files''',
                     then="CodeGen",
             else="WebScriptChange"))))) AS Indicator
        FROM Raw

      -- One row per file: overwrite counts on %TEMP%\o approximate the
      -- number of commands run
      LET PerFile = SELECT min(item=Timestamp) AS FirstSeen,
             max(item=Timestamp) AS LastSeen,
             Indicator, OSPath, Filename,
             count() AS Records,
             sum(item=if(condition=Reasons =~ "FILE_CREATE", then=1, else=0)) AS Creates,
             sum(item=if(condition=Reasons =~ "FILE_DELETE", then=1, else=0)) AS Deletes,
             sum(item=if(condition=Reasons =~ "DATA_OVERWRITE|DATA_TRUNCATION", then=1, else=0)) AS Overwrites,
             sum(item=if(condition=Reasons =~ "RENAME_NEW_NAME", then=1, else=0)) AS RenamedTo,
             MFTId, Sequence
        FROM Classified
        GROUP BY OSPath, MFTId, Sequence

      SELECT FirstSeen, LastSeen,
             if(condition=Indicator =~ "WritableProbe|CommandOutput|ReportedWebShellName|Tooling",
                then="High",
             else=if(condition=Indicator = "WebScriptChange" AND (Creates > 0 OR RenamedTo > 0),
                     then="Medium", else="Low")) AS Confidence,
             Indicator, OSPath, Filename, Records,
             Creates, Deletes, Overwrites, RenamedTo, MFTId, Sequence
      FROM PerFile
      ORDER BY FirstSeen

  - name: AspNetErrors
    query: |
      LET Events = SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
             System.Computer AS Computer,
             System.EventID.Value AS EventID,
             join(array=EventData.Data, sep=" | ") AS Details
        FROM parse_evtx(filename=expand(path=ApplicationEvtx))
        WHERE System.EventID.Value IN (1309, 1310)
          AND System.Provider.Name =~ '''^ASP\.NET'''
          AND timestamp(epoch=System.TimeCreated.SystemTime) >= DateAfter

      LET Classified = SELECT EventTime, Computer, EventID,
             Tidy(S=join(sep=",", array=[
               if(condition=Details =~ '''WinSxS|aspnet_webadmin''',
                  then="WinSxSCarrier", else=""),
               if(condition=Details =~ '''leading \.\. to exit above the top directory|\\\.{3,}\\|/\.{3,}/''',
                  then="Traversal", else=""),
               if(condition=Details =~ VBConstructorRegex OR Details =~ GuardRepairRegex
                    OR Details =~ '''Shared\s+Sub\s+New|HttpContext\.Current|#Const|R\(__ctrl\)''',
                  then="InjectedCode", else=""),
               if(condition=Details =~ MarkerRegex, then="PoCMarker", else=""),
               if(condition=Details =~ EncodedQuoteRegex, then="EncodedQuote", else=""),
               if(condition=Details =~ '''HttpCompileException|HttpParseException|BC3[0-9]{4}|compilation error''',
                  then="CompileError", else="")])) AS Indicators,
             parse_string_with_regex(string=Details,
               regex='''(?P<Url>https?://[^\s|]+)''').Url AS RequestUrl,
             Details
        FROM Events

      SELECT EventTime,
             if(condition=Indicators =~ "WinSxSCarrier|InjectedCode|PoCMarker",
                then="High",
             else=if(condition=Indicators =~ "Traversal|EncodedQuote",
                     then="Medium", else="Low")) AS Confidence,
             Indicators, EventID, RequestUrl, Computer, Details
      FROM Classified
      WHERE IncludeAllAspNetErrors
         OR Indicators =~ "WinSxSCarrier|Traversal|InjectedCode|PoCMarker|EncodedQuote"
      ORDER BY EventTime

  - name: AccountsAndPersistence
    query: |
      -- Command and arguments of a scheduled task, from its XML (matching
      -- the whole XML would hit its http:// schema namespace)
      LET TaskCommand(X) = format(format="%v %v", args=[
          parse_string_with_regex(string=X,
            regex='''<Command>(?P<C>[^<]*)</Command>''').C || "",
          parse_string_with_regex(string=X,
            regex='''<Arguments>(?P<A>[^<]*)</Arguments>''').A || ""])

      LET Security = SELECT * FROM foreach(
        row={ SELECT OSPath FROM glob(globs=expand(path=SecurityEvtxGlob)) },
        query={
          SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
                 System.Computer AS Computer,
                 "Security/" + str(str=System.EventID.Value) AS EventSource,
                 if(condition=System.EventID.Value = 4720, then="Account created",
                 else=if(condition=System.EventID.Value = 4722, then="Account enabled",
                 else=if(condition=System.EventID.Value = 4724, then="Password reset",
                 else=if(condition=System.EventID.Value = 4738, then="Account changed",
                 else=if(condition=System.EventID.Value = 4698, then="Scheduled task created",
                 else="Added to group"))))) AS Action,
                 EventData.SubjectUserName AS Subject,
                 EventData.SubjectUserSid AS SubjectSid,
                 if(condition=System.EventID.Value = 4698, then=EventData.TaskName,
                 else=if(condition=System.EventID.Value IN (4728, 4732, 4756),
                         then=format(format="%v <- %v",
                                     args=[EventData.TargetUserName, EventData.MemberSid]),
                         else=EventData.TargetUserName)) AS Target,
                 if(condition=System.EventID.Value = 4698,
                    then=TaskCommand(X=EventData.TaskContent), else="") AS Details,
                 OSPath
          FROM parse_evtx(filename=OSPath)
          WHERE System.EventID.Value IN (4720, 4722, 4724, 4728, 4732, 4738, 4756, 4698)
            AND timestamp(epoch=System.TimeCreated.SystemTime) >= DateAfter
        })

      LET Services = SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
             System.Computer AS Computer,
             "System/7045" AS EventSource,
             "Service installed" AS Action,
             EventData.AccountName AS Subject,
             "" AS SubjectSid,
             EventData.ServiceName AS Target,
             EventData.ImagePath AS Details,
             expand(path=SystemEvtx) AS OSPath
        FROM parse_evtx(filename=expand(path=SystemEvtx))
        WHERE System.EventID.Value = 7045
          AND timestamp(epoch=System.TimeCreated.SystemTime) >= DateAfter

      LET LocalUsers = SELECT NULL AS EventTime,
             "" AS Computer,
             "WMI/Win32_UserAccount" AS EventSource,
             "Local account present" AS Action,
             "" AS Subject,
             SID AS SubjectSid,
             Name AS Target,
             format(format="Disabled=%v %v", args=[Disabled, Description]) AS Details,
             "" AS OSPath
        FROM wmi(query="SELECT Name, SID, Disabled, Description FROM Win32_UserAccount WHERE LocalAccount = TRUE")
        WHERE Name =~ AccountNameRegex

      LET Flagged = SELECT *,
             Target =~ AccountNameRegex AS ReportedName,
             SubjectSid =~ AppPoolSidRegex AS AppPoolSubject,
             Details =~ CommandLineRegex OR Details =~ PersistenceRegex AS SuspiciousCommand,
             EventSource =~ "4720|4728|4732|4756" AS AccountOrGroupAdd
        FROM chain(a=Security, b=Services, c=LocalUsers)

      -- Routine admin activity (LAPS password changes, MDM / GPO / Office
      -- tasks, backup and vendor services) is dropped unless IncludeAllPersistence
      LET Kept = SELECT * FROM Flagged
        WHERE IncludeAllPersistence
           OR ReportedName OR AppPoolSubject OR SuspiciousCommand OR AccountOrGroupAdd

      -- Repeated registrations of the same task or service: one row
      SELECT min(item=EventTime) AS FirstSeen,
             max(item=EventTime) AS LastSeen,
             count() AS Count,
             if(condition=ReportedName OR AppPoolSubject OR SuspiciousCommand,
                then="High",
             else=if(condition=AccountOrGroupAdd, then="Medium", else="Low")) AS Confidence,
             Action, Target, Subject, SubjectSid, Details, EventSource, Computer
      FROM Kept
      GROUP BY EventSource, Target, Details, Subject
      ORDER BY FirstSeen

  - name: IISModules
    query: |
      -- Native modules, ISAPI filters and ISAPI extension handlers load a DLL
      -- into w3wp; managed modules and handlers load a .NET type. Read from
      -- applicationHost.config and the site / framework web.config files.
      LET ModuleConfigs = SELECT Config, StatOf(P=Config)[0].Mtime AS ConfigMtime,
             read_file(filename=Config, length=20000000) AS Text
        FROM chain(
          a={ SELECT expand(path=AppHostConfig) AS Config FROM scope() },
          b={ SELECT str(str=OSPath) AS Config FROM glob(globs=SiteCfgGlobs.G) })
        GROUP BY Config

      LET Sections(T, Re) = SELECT Body
        FROM parse_records_with_regex(accessor="data", file=T, regex=Re)

      LET Elements(T, Tag) = SELECT Attrs
        FROM parse_records_with_regex(accessor="data", file=T,
             regex='<' + Tag + '''\s(?P<Attrs>[^>]*?)/?>''')

      LET Attr(A, N) = parse_string_with_regex(string=A,
             regex='''\b''' + N + '''\s*=\s*"(?P<V>[^"]*)"''').V

      -- %IIS_BIN% is only defined inside IIS
      LET Image(P) = expand(path=regex_replace(source=P, re='''%IIS_BIN%''',
             replace='''%SystemRoot%\System32\inetsrv'''))

      LET Entries = SELECT * FROM foreach(row=ModuleConfigs, query={
          SELECT * FROM chain(
            a={ SELECT Config, ConfigMtime, "NativeModule" AS Kind,
                       Attr(A=Attrs, N="name") AS Name,
                       Image(P=Attr(A=Attrs, N="image")) AS Target
                FROM foreach(row=Sections(T=Text,
                       Re='''(?s)<globalModules(?:\s[^>]*[^/])?>(?P<Body>.*?)</globalModules>'''),
                     query={ SELECT Attrs FROM Elements(T=Body, Tag="add") }) },
            b={ SELECT Config, ConfigMtime, "IsapiFilter" AS Kind,
                       Attr(A=Attrs, N="name") AS Name,
                       Image(P=Attr(A=Attrs, N="path")) AS Target
                FROM foreach(row=Sections(T=Text,
                       Re='''(?s)<isapiFilters(?:\s[^>]*[^/])?>(?P<Body>.*?)</isapiFilters>'''),
                     query={ SELECT Attrs FROM Elements(T=Body, Tag="filter") }) },
            c={ SELECT Config, ConfigMtime,
                       if(condition=Attr(A=Attrs, N="type"), then="ManagedHandler",
                          else="IsapiHandler") AS Kind,
                       Attr(A=Attrs, N="name") AS Name,
                       Attr(A=Attrs, N="type") || Image(P=Attr(A=Attrs, N="scriptProcessor")) AS Target
                FROM foreach(row=Sections(T=Text,
                       Re='''(?s)<(?:handlers|httpHandlers)(?:\s[^>]*[^/])?>(?P<Body>.*?)</(?:handlers|httpHandlers)>'''),
                     query={ SELECT Attrs FROM Elements(T=Body, Tag="add") })
                WHERE Attr(A=Attrs, N="type")
                   OR (Attr(A=Attrs, N="modules") =~ '''IsapiModule'''
                       AND Attr(A=Attrs, N="scriptProcessor") =~ '''\.dll$''') },
            d={ SELECT Config, ConfigMtime, "ManagedModule" AS Kind,
                       Attr(A=Attrs, N="name") AS Name,
                       Attr(A=Attrs, N="type") AS Target
                FROM foreach(row=Sections(T=Text,
                       Re='''(?s)<(?:modules|httpModules)(?:\s[^>]*[^/])?>(?P<Body>.*?)</(?:modules|httpModules)>'''),
                     query={ SELECT Attrs FROM Elements(T=Body, Tag="add") })
                WHERE Attr(A=Attrs, N="type") })
        })

      -- One row per loaded DLL or .NET type and config file. DLLs get
      -- signature and times: native IIS modules and ISAPI DLLs are almost
      -- always signed by Microsoft or a vendor (unlike site bin DLLs).
      LET Grouped = SELECT Kind, Target, Config, ConfigMtime,
             join(sep=", ", array=enumerate(items=Name)[:5]) AS Names,
             count() AS Registrations
        FROM Entries
        WHERE Target
        GROUP BY Kind, Target, Config

      LET Native = SELECT *, StatOf(P=Target)[0] AS Img,
             authenticode(filename=Target) AS Sig
        FROM Grouped
        WHERE Kind =~ "NativeModule|IsapiFilter|IsapiHandler"

      LET NativeChecked = SELECT *,
             Img AND NOT Sig.Trusted =~ "^(trusted|unknown)" AS Untrusted,
             Sig.Trusted = "trusted" AND NOT Sig.SubjectName =~ MicrosoftSignerRegex AS VendorSigned,
             Img.Btime >= DateAfter OR Img.Mtime >= DateAfter AS ImageAfterDate,
             Target =~ WritablePathRegex AS WritablePath
        FROM Native

      LET NativeRows = SELECT
             if(condition=Untrusted AND (ImageAfterDate OR WritablePath), then="High",
             else=if(condition=Untrusted OR (VendorSigned AND ImageAfterDate), then="Medium",
             else="Low")) AS Confidence,
             Tidy(S=join(sep=",", array=[
               if(condition=NOT Img, then="ImageMissing", else=""),
               if(condition=Untrusted, then="UnsignedOrUntrusted", else=""),
               if(condition=VendorSigned, then="NonMicrosoftSigner", else=""),
               if(condition=ImageAfterDate, then="ImageCreatedOrModifiedAfterDate", else=""),
               if(condition=WritablePath, then="WritablePath", else="")])) AS Indicators,
             Kind, Names, Target, Sig.SubjectName AS Signer, Sig.Trusted AS Trusted,
             Img.Btime AS Btime, Img.Mtime AS Mtime, Img.Size AS Size,
             Config, ConfigMtime, Registrations
        FROM NativeChecked

      -- .NET types: non default types, Medium when the registering config
      -- changed after DateAfter. Look for the assembly in the site bin folder.
      LET ManagedRows = SELECT
             if(condition=NOT Target =~ DefaultManagedTypeRegex AND ConfigMtime >= DateAfter,
                then="Medium", else="Low") AS Confidence,
             Tidy(S=join(sep=",", array=[
               if(condition=NOT Target =~ DefaultManagedTypeRegex, then="NonDefaultType", else=""),
               if(condition=ConfigMtime >= DateAfter, then="ConfigChangedAfterDate", else="")])) AS Indicators,
             Kind, Names, Target, NULL AS Signer, NULL AS Trusted,
             NULL AS Btime, NULL AS Mtime, NULL AS Size,
             Config, ConfigMtime, Registrations
        FROM Grouped
        WHERE Kind =~ "Managed"
          AND (IncludeAllModules OR NOT Target =~ DefaultManagedTypeRegex)

      SELECT Confidence, Indicators, Kind, Names, Target, Signer, Trusted,
             Btime, Mtime, Size,
             if(condition=Kind =~ "Native|Isapi" AND Confidence =~ "High|Medium",
                then=hash(path=Target).SHA256) AS SHA256,
             Config, ConfigMtime, Registrations
      FROM chain(a=NativeRows, b=ManagedRows)
      WHERE IncludeAllModules OR Confidence =~ "High|Medium"

  - name: AuthBypassLogs
    query: |
      -- CVE-2026-105519 heuristic: anonymous 200 responses to paths that
      -- web.config restricts (deny users="?" or "*"), per site.

      -- Escape a string for use inside a regex
      LET Escape(S) = regex_replace(source=S,
          re='''([.+*?()\[\]{}|^$\\])''', replace='''\$1''')

      -- Every web.config in each IIS application, with its URL folder
      LET AppConfigs = SELECT * FROM foreach(row=AppMap, query={
          SELECT SiteId, OSPath,
                 regex_replace(re="/{2,}", replace="/",
                   source=AppPath + "/" + regex_replace(re='''\\''', replace="/",
                     source=regex_replace(source=DirOf(P=OSPath), replace="",
                       re="^" + Escape(S=PhysicalPath + "\\")))) AS FolderUrl,
                 read_file(filename=OSPath, length=4000000) AS Data
          FROM glob(globs=["web.config", "**3/web.config"], root=PhysicalPath)
        })

      LET Rules = SELECT * FROM foreach(row=AppConfigs, query={
          SELECT * FROM chain(
            a={ SELECT SiteId, OSPath AS ConfigPath, FolderUrl AS Prefix
                FROM scope()
                WHERE regex_replace(source=Data,
                        re='''(?s)<location\s.*?</location>''', replace="")
                      =~ DenyRegex },
            b={ SELECT SiteId, OSPath AS ConfigPath,
                       regex_replace(re="/{2,}", replace="/",
                         source=FolderUrl + LocPath) AS Prefix
                FROM parse_records_with_regex(accessor="data", file=Data,
                  regex='''(?s)<location\s[^>]*?path="(?P<LocPath>[^"]*)"[^>]*>(?P<LocBody>.*?)</location>''')
                WHERE LocBody =~ DenyRegex })
        })

      LET Protected <= SELECT SiteId, Prefix, ConfigPath,
             format(format="%v|%v", args=[SiteId, Prefix]) AS K
        FROM Rules
        GROUP BY K

      LET Escaped <= SELECT Escape(S=Prefix) AS E FROM Protected

      LET PrefixRegex <= " [A-Z]+ (" + join(sep="|", array=Escaped.E) + ")"

      LET RuleFor(Stem, Site) = SELECT Prefix, ConfigPath
        FROM Protected
        WHERE (NOT Site OR SiteId = Site)
          AND Stem =~ "^" + Escape(S=Prefix)
        LIMIT 1

      LET FileList = SELECT OSPath, Mtime,
             parse_string_with_regex(string=str(str=OSPath),
               regex='''W3SVC(?P<Id>[0-9]+)''').Id AS LogSite
        FROM glob(globs=AllGlobs)
        WHERE NOT IsDir
          AND Mtime >= AuthBypassAfter
          AND NOT OSPath =~ "HTTPERR"
        GROUP BY OSPath

      LET Files = SELECT *, FieldsLine(P=OSPath)[0].Line AS Header
        FROM FileList

      LET Raw = SELECT * FROM foreach(row=Files, workers=Workers, query={
          SELECT OSPath, LogSite, Line, Header
          FROM parse_lines(filename=OSPath)
          WHERE Line =~ PrefixRegex AND NOT Line =~ "^#"
        })

      LET Hits = SELECT OSPath, LogSite, Line, F,
             RuleFor(Stem=F.UriStem, Site=LogSite)[0] AS Rule
        FROM foreach(row=Raw, query={
          SELECT OSPath, LogSite, Line,
                 ParseLine(L=Line, H=Header, E=FALSE) AS F
          FROM scope() })
        WHERE F.Status = "200"
          AND F.Username = "-"
          AND (F.UriStem =~ OddPathRegex OR NOT F.UriStem =~ PublicPathRegex)
          AND timestamp(string=F.Date + "T" + F.Time + "Z") >= AuthBypassAfter

      LET Grouped = SELECT F.ClientIP AS ClientIP,
             F.UriStem AS UriStem,
             LogSite AS Site,
             count() AS Requests,
             min(item=timestamp(string=F.Date + "T" + F.Time + "Z")) AS FirstSeen,
             max(item=timestamp(string=F.Date + "T" + F.Time + "Z")) AS LastSeen,
             Rule.Prefix AS ProtectedPrefix,
             Rule.ConfigPath AS ConfigPath,
             Line AS ExampleLine,
             OSPath,
             format(format="%v|%v|%v", args=[LogSite, F.ClientIP, F.UriStem]) AS K
        FROM Hits
        WHERE Rule
        GROUP BY K

      SELECT * FROM if(condition=Protected, then={
          SELECT if(condition=UriStem =~ OddPathRegex, then="Medium", else="Low") AS Confidence,
                 UriStem =~ OddPathRegex AS OddPath,
                 ClientIP, UriStem, Requests, FirstSeen, LastSeen, Site,
                 ProtectedPrefix, ConfigPath, ExampleLine, OSPath
          FROM Grouped
          ORDER BY FirstSeen
        })

  - name: IIS2BleedLogs
    query: |
      LET FileList = SELECT OSPath, Mtime
        FROM glob(globs=AllGlobs)
        WHERE NOT IsDir AND Mtime >= IIS2BleedAfter
        GROUP BY OSPath

      LET Files = SELECT OSPath, Mtime, FieldsLine(P=OSPath)[0].Line AS Header
        FROM FileList

      LET Raw = SELECT * FROM foreach(row=Files, workers=Workers, query={
          SELECT OSPath, Line, Header
          FROM parse_lines(filename=OSPath)
          WHERE (Line =~ '''~\d''' OR Line =~ " 206 ") AND NOT Line =~ "^#"
        })

      LET Parsed = SELECT OSPath,
          ParseLine(L=Line, H=Header,
                    E=OSPath =~ '''\\httperr[^\\]*$''') AS F
        FROM Raw

      LET Rows = SELECT OSPath,
          format(format="%v|%v", args=[OSPath, F.ClientIP]) AS GroupKey,
          F.ClientIP AS ClientIP,
          timestamp(string=F.Date + "T" + F.Time + "Z") AS EventTime,
          F.UriStem AS UriStem,
          F.UriStem =~ ShortNameRegex AS IsShort,
          F.UriStem =~ ConfigShortNameRegex AS IsConfigShort,
          F.UriStem =~ ShortNameRegex AND F.Win32Status = "0" AS ShortExists,
          F.Status = "206" AS Is206
        FROM Parsed
        WHERE F.ClientIP AND (F.Status = "206" OR F.UriStem =~ ShortNameRegex)

      LET Stats = SELECT OSPath, ClientIP,
          min(item=EventTime) AS FirstSeen,
          max(item=EventTime) AS LastSeen,
          sum(item=if(condition=IsShort, then=1, else=0)) AS ShortNameRequests,
          sum(item=if(condition=IsConfigShort, then=1, else=0)) AS ConfigShortNameRequests,
          sum(item=if(condition=ShortExists, then=1, else=0)) AS ShortNameWin32Status0,
          sum(item=if(condition=Is206, then=1, else=0)) AS Partial206,
          enumerate(items=if(condition=IsShort, then=UriStem, else="")) AS AllUris
        FROM Rows
        WHERE EventTime >= IIS2BleedAfter
        GROUP BY GroupKey

      SELECT if(condition=ConfigShortNameRequests > 0 AND Partial206 > 0, then="High",
             else=if(condition=ShortNameRequests > 0 AND Partial206 > 0, then="Medium",
                     else="Low")) AS Confidence,
             ClientIP, FirstSeen, LastSeen,
             ShortNameRequests, ConfigShortNameRequests,
             ShortNameWin32Status0, Partial206,
             regex_replace(
                 source=regex_replace(source=join(array=AllUris, sep=" "),
                                      re=" {2,}", replace=" "),
                 re="^ | $", replace="") AS ShortNameUris,
             OSPath
      FROM Stats
      WHERE ShortNameRequests > 0
        AND (Partial206 > 0 OR IncludeShortNameOnly)

  - name: Crashes
    query: |
      LET Events = SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
             System.Computer AS Computer,
             System.EventID.Value AS EventID,
             System.Provider.Name AS Provider,
             serialize(item=EventData) AS Details
        FROM parse_evtx(filename=expand(path=SystemEvtx))
        WHERE System.EventID.Value IN (41, 1001, 6008)

      LET CrashEvents = SELECT EventTime, Computer,
             format(format="System/%v", args=EventID) AS Source,
             if(condition=Details =~ '''0x0000003b|0x0000012e|"BugcheckCode": (59|302),''',
                then="Bugcheck 0x3B / 0x12E (IIS2Bleed crash candidate)",
             else=if(condition=EventID = 1001, then="Bugcheck (other)",
                     else="Unexpected shutdown")) AS Indicator,
             Details, "" AS OSPath, 0 AS Size
        FROM Events
        WHERE EventTime >= IIS2BleedAfter
          AND (EventID != 1001 OR Provider =~ "WER-SystemErrorReporting|BugCheck")
          AND (IncludeLowFidelity OR Indicator =~ "IIS2Bleed")

      LET Dumps = SELECT Mtime AS EventTime, "" AS Computer,
             "Dump file" AS Source,
             "Kernel dump on disk" AS Indicator,
             "" AS Details, OSPath, Size
        FROM glob(globs=split(string=expand(path=DumpGlobs), sep_string=","))
        WHERE NOT IsDir AND Mtime >= IIS2BleedAfter
          AND (IncludeLowFidelity OR CrashEvents)

      SELECT * FROM chain(a=CrashEvents, b=Dumps)

  - name: ViewStateEvents
    query: |
      LET Events = SELECT timestamp(epoch=System.TimeCreated.SystemTime) AS EventTime,
             System.Computer AS Computer,
             System.EventID.Value AS EventID,
             System.Provider.Name AS Provider,
             serialize(item=EventData) AS Details
        FROM parse_evtx(filename=expand(path=ApplicationEvtx))
        WHERE System.EventID.Value = 1316
          AND System.Provider.Name =~ "ASP.NET"

      SELECT EventTime, Computer, EventID, Provider,
             Details =~ "viewstate" AS MentionsViewState,
             Details
      FROM Events
      WHERE EventTime >= IIS2BleedAfter

column_types:
  - name: EventTime
    type: timestamp
  - name: FirstSeen
    type: timestamp
  - name: LastSeen
    type: timestamp
````



