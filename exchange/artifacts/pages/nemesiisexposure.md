# Windows.Applications.NemesIISExposure

Scopes exposure to the December 2026 IIS vulnerabilities. Run as a hunt
across servers to find the in scope population and its patch state.

- NemesIIS (CVE-2026-142748): classic ASP.NET on .NET Framework in IIS.
  Fixed by the .NET Framework update. ASP.NET Core is not affected.
- IIS2Bleed (CVE-2026-145705): HTTP.sys with HTTP/2 or HTTP/3. Fixed by
  the Windows cumulative update. Leaks explicit machineKeys.
- CVE-2026-105519: IIS path equivalence access bypass for apps using ASP.NET
  Forms authentication with configuration based access restrictions. Fixed
  by the 10 December 2026 out-of-band Windows update.

Sources:

- Summary: one row per host with a NemesIIS exposure verdict, the patch
  state of each vulnerability with its fix KB and fixed build
  (NemesIISPatch from the System.Web.dll versions, IIS2BleedPatch,
  CVE_2026_105519_Patch), the OS build, HTTP.sys and System.Web.dll
  versions, last boot time and whether a reboot is pending.
  NemesIISFixedVersion is the fixed System.Web.dll build for each installed
  4.x branch (the .NET fix KB depends on the OS and .NET version: see
  Hotfixes). The 3.5 runtime has no single fixed build: check Framework.
- AppPools / Sites: managed pools, identities, bindings, physical paths.
- Framework: .NET Framework release keys and System.Web.dll versions,
  compared to the fixed builds for CVE-2026-142748. FileBuildTime is the
  file modification time (when Microsoft built it), not the install time:
  use Hotfixes for when the update was applied.
- Carrier: WinSxS aspnet_webadmin default.aspx carrier files.
- WebConfig: targetFramework / legacy path handling / tempDirectory, and
  the CVE-2026-105519 preconditions: Forms authentication and
  configuration based access restrictions (deny rules for anonymous or all
  users, at the folder or in <location> blocks). Settings inherited from
  parent configs are not resolved.
- Hotfixes: installed updates.
- IISPatch: CVE-2026-105519 (IIS path equivalence access bypass, fixed by
  the 10 December 2026 out-of-band update). OS build / UBR against the
  out-of-band builds. Hosts on the 8 December update are still
  vulnerable to this one.
- HttpSysPatch: OS build / UBR against the published IIS2Bleed fixed
  builds. Windows Server 2016 is not in Microsoft's affected list:
  reported as Unconfirmed against the December 2026 update (14393.9782).
- IISPatch and HttpSysPatch also check the reboot: a fix is not active
  until the host restarts (HTTP.sys is a kernel driver). RebootState
  compares the last boot with the install date of the fix KB from the
  installed updates, and the servicing pending reboot markers.
  PatchState says NOT ACTIVE when the build or KB is fixed but a reboot is
  still needed. Hot patch KBs need no restart. The install date has no
  time of day: a boot on that day is reported as Check.
- HttpProtocols: HTTP/2 and HTTP/3 registry state (mitigation = all 0).
- ShortNames: per web.config, whether the file actually has an 8.3 short
  name (WEB~1.CON to WEB~4.CON are tested) and whether it holds an explicit
  machineKey, with a LeakExposure rating. The IIS2Bleed web.config leak
  needs the short name. Also shows the NTFS 8.3 creation policy.
- MachineKeys: web.config files with an explicit machineKey or connection
  strings. Key values are NOT returned. Rotate after patching.


---

````yaml
name: Windows.Applications.NemesIISExposure
author: Matt Green - @mgreen27
description: |
  Scopes exposure to the December 2026 IIS vulnerabilities. Run as a hunt
  across servers to find the in scope population and its patch state.

  - NemesIIS (CVE-2026-142748): classic ASP.NET on .NET Framework in IIS.
    Fixed by the .NET Framework update. ASP.NET Core is not affected.
  - IIS2Bleed (CVE-2026-145705): HTTP.sys with HTTP/2 or HTTP/3. Fixed by
    the Windows cumulative update. Leaks explicit machineKeys.
  - CVE-2026-105519: IIS path equivalence access bypass for apps using ASP.NET
    Forms authentication with configuration based access restrictions. Fixed
    by the 10 December 2026 out-of-band Windows update.

  Sources:

  - Summary: one row per host with a NemesIIS exposure verdict, the patch
    state of each vulnerability with its fix KB and fixed build
    (NemesIISPatch from the System.Web.dll versions, IIS2BleedPatch,
    CVE_2026_105519_Patch), the OS build, HTTP.sys and System.Web.dll
    versions, last boot time and whether a reboot is pending.
    NemesIISFixedVersion is the fixed System.Web.dll build for each installed
    4.x branch (the .NET fix KB depends on the OS and .NET version: see
    Hotfixes). The 3.5 runtime has no single fixed build: check Framework.
  - AppPools / Sites: managed pools, identities, bindings, physical paths.
  - Framework: .NET Framework release keys and System.Web.dll versions,
    compared to the fixed builds for CVE-2026-142748. FileBuildTime is the
    file modification time (when Microsoft built it), not the install time:
    use Hotfixes for when the update was applied.
  - Carrier: WinSxS aspnet_webadmin default.aspx carrier files.
  - WebConfig: targetFramework / legacy path handling / tempDirectory, and
    the CVE-2026-105519 preconditions: Forms authentication and
    configuration based access restrictions (deny rules for anonymous or all
    users, at the folder or in <location> blocks). Settings inherited from
    parent configs are not resolved.
  - Hotfixes: installed updates.
  - IISPatch: CVE-2026-105519 (IIS path equivalence access bypass, fixed by
    the 10 December 2026 out-of-band update). OS build / UBR against the
    out-of-band builds. Hosts on the 8 December update are still
    vulnerable to this one.
  - HttpSysPatch: OS build / UBR against the published IIS2Bleed fixed
    builds. Windows Server 2016 is not in Microsoft's affected list:
    reported as Unconfirmed against the December 2026 update (14393.9782).
  - IISPatch and HttpSysPatch also check the reboot: a fix is not active
    until the host restarts (HTTP.sys is a kernel driver). RebootState
    compares the last boot with the install date of the fix KB from the
    installed updates, and the servicing pending reboot markers.
    PatchState says NOT ACTIVE when the build or KB is fixed but a reboot is
    still needed. Hot patch KBs need no restart. The install date has no
    time of day: a boot on that day is reported as Check.
  - HttpProtocols: HTTP/2 and HTTP/3 registry state (mitigation = all 0).
  - ShortNames: per web.config, whether the file actually has an 8.3 short
    name (WEB~1.CON to WEB~4.CON are tested) and whether it holds an explicit
    machineKey, with a LeakExposure rating. The IIS2Bleed web.config leak
    needs the short name. Also shows the NTFS 8.3 creation policy.
  - MachineKeys: web.config files with an explicit machineKey or connection
    strings. Key values are NOT returned. Rotate after patching.

reference:
  - https://www.huntress.com/blog/nemesiis-exploitation-iis-aspnet
  - https://censys.com/advisory/cve-2026-105519
  - https://iis2bleed.com/
  - https://www.stingrai.io/blog/iis2bleed-cve-2026-145705-http-sys-check-fix

type: CLIENT

precondition: SELECT OS FROM info() WHERE OS = 'windows'

parameters:
  - name: AppHostConfig
    default: '%SystemRoot%\System32\inetsrv\config\applicationHost.config'
  - name: CarrierGlob
    default: '%SystemRoot%\WinSxS\*aspnet_webadmin_b03f5f7f11d50a3a*\default.aspx'
  - name: SystemWebGlob
    default: '%SystemRoot%\Microsoft.NET\Framework*\v*\System.Web.dll'
  - name: ProductRegex
    description: Physical path / site name hints for products reported as exposed.
    type: regex
    default: 'Exchange Server|\\ClientAccess\\|\\RDWeb|WSUS|Update Services|Citrix|StoreFront'
  - name: PrivilegedIdentityRegex
    type: regex
    default: 'LocalSystem|SpecificUser'
  - name: HttpSys
    default: '%SystemRoot%\System32\drivers\http.sys'
  - name: SearchAllDrives
    description: Also search `\inetpub` on every fixed drive for web.config files.
    type: bool
    default: Y
  - name: ExtraWebConfigGlobs
    description: Comma separated extra globs for web.config files.
    default: '%SystemDrive%\inetpub\**\web.config'
  - name: DenyRegex
    description: Configuration based access restriction (deny anonymous or all users).
    type: regex
    default: '<deny\s[^>]*users\s*=\s*"[^"]*[?*]'
  - name: OOBFixedBuilds
    description: CVE-2026-105519 fixed UBR per OS build (10 December 2026 out-of-band update).
    type: csv
    default: |
      Build,Edition,FixedUBR,KB
      14393,Server,9784,KB5143581
      14393,Client,9784,KB5143581
      17763,Server,9625,KB5143582
      17763,Client,9625,KB5143582
      19044,Client,7943,KB5143583
      19045,Client,7943,KB5143583
      20348,Server,6019,KB5143584
      26100,Server,34034,KB5143580 (hotpatch KB5143588: check update history if below)
      26100,Client,10251,KB5143579 (hotpatch KB5143587: check update history if below)
      26200,Client,10251,KB5143579 (hotpatch KB5143587: check update history if below)
      26300,Client,10251,KB5143579 (hotpatch KB5143587: check update history if below)
      28000,Client,3782,KB5143578
  - name: FixedBuilds
    description: December 2026 update UBR per OS build (the hot patch build where that is lower). Listed = N means Microsoft does not list the OS as affected, so the fix is unconfirmed.
    type: csv
    default: |
      Build,Edition,FixedUBR,KB,Listed
      26100,Server,33917,KB5134635 (hotpatch KB5134633),Y
      20348,Server,6016,KB5133464,Y
      17763,Server,9623,KB5134640,Y
      17763,Client,9623,KB5134640,Y
      26100,Client,10185,KB5135566 (hotpatch KB5135659),Y
      26200,Client,10185,KB5135566 (hotpatch KB5135659),Y
      26300,Client,10185,KB5135566 (hotpatch KB5135659),Y
      28000,Client,3779,KB5135564,Y
      19044,Client,7940,KB5134642,Y
      19045,Client,7940,KB5134642,Y
      14393,Server,9782,KB5134786 (December 2026 CU; CVE not listed for this OS),N
      14393,Client,9782,KB5134786 (December 2026 CU; CVE not listed for this OS),N

export: |
  LET Coalesce(A, B) = if(condition=A, then=A, else=B)

  LET Attr(Data, Name) = parse_string_with_regex(
      string=Data, regex=Name + '''="(?P<V>[^"]*)"''').V

  LET AppHostData = read_file(filename=expand(path=AppHostConfig), length=20000000)

  LET PoolSection = parse_string_with_regex(string=AppHostData,
      regex='''(?s)<applicationPools>(?P<S>.*?)</applicationPools>''').S

  LET PoolDefaults = parse_string_with_regex(string=PoolSection,
      regex='''(?s)<applicationPoolDefaults(?P<S>.*?)(?:</applicationPoolDefaults>|/>)''').S

  LET DefaultRuntime = if(condition=PoolDefaults =~ "managedRuntimeVersion=",
      then=Attr(Data=PoolDefaults, Name="managedRuntimeVersion"),
      else="v2.0")

  LET DefaultIdentity = if(condition=PoolDefaults =~ "identityType=",
      then=Attr(Data=PoolDefaults, Name="identityType"),
      else="ApplicationPoolIdentity")

  LET DefaultAppPool = Attr(Data=parse_string_with_regex(string=AppHostData,
      regex='''(?s).*<applicationDefaults(?P<S>[^>]*)>''').S,
      Name="applicationPool")

  LET Pools = SELECT
      Attr(Data=Attrs, Name="name") AS Pool,
      if(condition=Attrs =~ "managedRuntimeVersion=",
         then=Attr(Data=Attrs, Name="managedRuntimeVersion"),
         else=DefaultRuntime) AS ManagedRuntimeVersion,
      Coalesce(A=Attr(Data=Attrs, Name="managedPipelineMode"), B="Integrated") AS PipelineMode,
      Coalesce(A=Attr(Data=Attrs, Name="enable32BitAppOnWin64"), B="false") AS Enable32Bit,
      if(condition=Body =~ "identityType=",
         then=Attr(Data=Body, Name="identityType"),
         else=DefaultIdentity) AS IdentityType,
      Attr(Data=Body, Name="userName") AS UserName
    FROM parse_records_with_regex(accessor="data",
      file=Coalesce(A=PoolSection, B=""),
      regex='''(?s)<add\s(?P<Attrs>[^>]*?)(?:/>|>(?P<Body>.*?)</add>)''')

  LET ManagedPools = SELECT *, ManagedRuntimeVersion != "" AS ManagedCode
    FROM Pools

  LET SiteRows = SELECT
      Attr(Data=Attrs, Name="name") AS Site,
      Attr(Data=Attrs, Name="id") AS SiteId,
      Body
    FROM parse_records_with_regex(accessor="data",
      file=Coalesce(A=AppHostData, B=""),
      regex='''(?s)<site\s(?P<Attrs>[^>]*)>(?P<Body>.*?)</site>''')

  LET SiteBindings(Body) = SELECT Protocol + " " + Binding AS B
    FROM parse_records_with_regex(accessor="data", file=Body,
      regex='''<binding\s[^>]*?protocol="(?P<Protocol>[^"]*)"[^>]*?bindingInformation="(?P<Binding>[^"]*)"''')

  LET Apps = SELECT * FROM foreach(row=SiteRows, query={
      SELECT Site, SiteId,
             SiteBindings(Body=Body).B AS Bindings,
             Attr(Data=AAttrs, Name="path") AS AppPath,
             Coalesce(A=Attr(Data=AAttrs, Name="applicationPool"),
                B=Coalesce(A=Attr(Data=Body, Name="<applicationDefaults applicationPool"),
                     B=Coalesce(A=DefaultAppPool, B="DefaultAppPool"))) AS AppPool,
             expand(path=Attr(Data=ABody, Name="physicalPath")) AS PhysicalPath
      FROM parse_records_with_regex(accessor="data", file=Body,
        regex='''(?s)<application\s(?P<AAttrs>[^>]*)>(?P<ABody>.*?)</application>''')
    })

  LET PoolApps(Pool) = SELECT Site + AppPath AS A FROM Apps WHERE AppPool = Pool

  LET SiteB = SELECT Site, Bindings FROM Apps GROUP BY Site

  LET Carriers = SELECT OSPath, Size, Mtime, Btime
    FROM glob(globs=expand(path=CarrierGlob))

  -- Reboot state. An installed fix is only active after the restart that
  -- completes it: HTTP.sys is a kernel driver, and IIS and ASP.NET load the
  -- new binaries when they start. Hot patch KBs need no restart.
  LET RebootMarkers = SELECT OSPath FROM glob(accessor="registry", globs=[
      '''HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending''',
      '''HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'''])

  LET LastBootTime = SELECT timestamp(epoch=BootTime) AS T FROM info()

  -- Installed updates. InstalledOn is a local date with no time of day.
  LET InstalledKBs = SELECT HotFixID, InstalledOn,
      timestamp(string=InstalledOn) AS InstalledDay
    FROM wmi(query="SELECT HotFixID, InstalledOn FROM Win32_QuickFixEngineering")
    WHERE HotFixID =~ "^KB[0-9]+$"

  -- Installed KBs named in a fixed build table KB cell, newest first
  LET KBsIn(K) = SELECT HotFixID, InstalledOn, InstalledDay,
      K =~ ("hotpatch\\s+" + HotFixID + "\\b") AS Hotpatch
    FROM InstalledKBs
    WHERE K =~ ("\\b" + HotFixID + "\\b")
    ORDER BY InstalledDay DESC

  -- The install date is a local calendar day (UTC-12 to UTC+14), parsed as
  -- midnight UTC. A boot more than 14 hours before that midnight is before
  -- the install day; one more than 36 hours after it is after the install day.
  LET BootBeforeInstall(Boot, KB) = KB.InstalledDay
      AND Boot.Unix < KB.InstalledDay.Unix - 50400

  LET BootAfterInstall(Boot, KB) = KB.InstalledDay
      AND Boot.Unix >= KB.InstalledDay.Unix + 129600

  LET NeedsReboot(Pending, Boot, KB) = Pending
      OR (NOT KB.Hotpatch AND BootBeforeInstall(Boot=Boot, KB=KB))

  LET RebootText(Pending, Boot, KB, Fixed) = if(condition=Pending,
        then="Reboot pending: installed updates are not active until restart",
      else=if(condition=KB.Hotpatch,
        then="Hot patch " + KB.HotFixID + " installed " + KB.InstalledOn + ": no restart needed",
      else=if(condition=BootBeforeInstall(Boot=Boot, KB=KB),
        then="Not rebooted since " + KB.HotFixID + " was installed (" + KB.InstalledOn + ")",
      else=if(condition=BootAfterInstall(Boot=Boot, KB=KB),
        then="Rebooted since " + KB.HotFixID + " was installed (" + KB.InstalledOn + ")",
      else=if(condition=KB.InstalledDay,
        then="Check: last boot is on the day " + KB.HotFixID + " was installed (" + KB.InstalledOn + ")",
      else=if(condition=KB.HotFixID,
        then=KB.HotFixID + " installed, no install date recorded",
      else=if(condition=Fixed,
        then="Fix KB not in installed updates (a later cumulative update can include it)",
        else="")))))))

  -- Patch state, shared by Summary, Framework, IISPatch and HttpSysPatch.
  -- Each stage only uses columns of the stage before: an alias is not in
  -- scope inside the SELECT that defines it.

  -- System.Web.dll copies and their CVE-2026-142748 (NemesIIS) state. Fixed
  -- builds (8 December 2026 updates): 4.8 = 4.8.4813.0, 4.8.1 = 4.8.9366.0,
  -- 4.6.2 to 4.7.2 = 4.7.4152.0
  LET SystemWebRaw = SELECT OSPath, Mtime,
      parse_pe(file=OSPath).VersionInformation.FileVersion AS FileVersion
    FROM glob(globs=expand(path=SystemWebGlob))

  LET SystemWebVer = SELECT OSPath, Mtime, FileVersion,
      parse_string_with_regex(string=FileVersion,
          regex="^(?P<Major>[0-9]+)\\.(?P<Minor>[0-9]+)\\.(?P<Build>[0-9]+)") AS V
    FROM SystemWebRaw

  LET SystemWebRows = SELECT OSPath AS Source,
      "" AS Version, "" AS Release,
      FileVersion,
      Mtime AS FileBuildTime,
      if(condition=V.Major = "4" AND V.Minor = "8" AND int(int=V.Build) >= 9000,
         then=if(condition=int(int=V.Build) >= 9366,
                 then="Patched (4.8.1 fixed build 4.8.9366.0)",
                 else="VULNERABLE: below 4.8.9366.0"),
      else=if(condition=V.Major = "4" AND V.Minor = "8",
         then=if(condition=int(int=V.Build) >= 4813,
                 then="Patched (4.8 fixed build 4.8.4813.0)",
                 else="VULNERABLE: below 4.8.4813.0"),
      else=if(condition=V.Major = "4" AND V.Minor = "7",
         then=if(condition=int(int=V.Build) >= 4152,
                 then="Patched (4.6.2 to 4.7.2 fixed build 4.7.4152.0)",
                 else="VULNERABLE: below 4.7.4152.0"),
      else=if(condition=V.Major = "2",
         then="3.5 runtime: fixed build varies by OS (reported 2.0.50727.8990 on Server 2016, .9192 on newer). Compare to the advisory",
         else="Unknown branch: compare to the advisory")))) AS NemesIISPatchState
    FROM SystemWebVer

  -- OS build, reboot markers and last boot
  LET HostVersion = SELECT ProductName, InstallationType,
      CurrentBuildNumber AS OSBuild,
      int(int=UBR) AS OSUBR,
      len(list=RebootMarkers) > 0 AS Pending,
      LastBootTime[0].T AS Boot
    FROM read_reg_key(globs='''HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion''')

  LET OOBFixFor(B, T) = SELECT FixedUBR, KB
    FROM OOBFixedBuilds
    WHERE str(str=Build) = str(str=B) AND T =~ Edition
    LIMIT 1

  LET CUFixFor(B, T) = SELECT FixedUBR, KB, Listed
    FROM FixedBuilds
    WHERE str(str=Build) = str(str=B) AND T =~ Edition
    LIMIT 1

  -- CVE-2026-105519: the 10 December out-of-band build
  LET OOBFix = SELECT *, OOBFixFor(B=OSBuild, T=InstallationType)[0] AS Fix
    FROM HostVersion

  LET OOBKB = SELECT *, KBsIn(K=Fix.KB || "")[0] AS FixKB
    FROM OOBFix

  LET OOBState = SELECT *,
      if(condition=NOT Fix,
         then="Unknown: build not in the out-of-band table",
      else=if(condition=OSUBR >= int(int=Fix.FixedUBR),
         then="Patched",
         else="VULNERABLE: below the 10 December out-of-band build")) AS BuildState,
      NeedsReboot(Pending=Pending, Boot=Boot, KB=FixKB) AS RebootNeeded
    FROM OOBKB

  LET IISPatchRows = SELECT ProductName, InstallationType, OSBuild, OSUBR,
      Fix.FixedUBR AS FixedUBR,
      Fix.KB AS KB,
      if(condition=RebootNeeded AND BuildState = "Patched",
         then="Patched on disk, NOT ACTIVE: reboot needed",
      else=if(condition=RebootNeeded AND FixKB.HotFixID,
         then="Fix installed, NOT ACTIVE: reboot needed",
         else=BuildState)) AS PatchState,
      RebootNeeded,
      RebootText(Pending=Pending, Boot=Boot, KB=FixKB,
                 Fixed=BuildState = "Patched") AS RebootState,
      Pending AS RebootPending,
      Boot AS LastBoot,
      FixKB.HotFixID AS FixKBInstalled,
      FixKB.InstalledOn AS FixInstalledOn
    FROM OOBState

  -- CVE-2026-145705 (IIS2Bleed): the December 2026 cumulative update.
  -- HTTP.sys is a kernel driver: the running copy is the one loaded at boot.
  LET CUFix = SELECT *, CUFixFor(B=OSBuild, T=InstallationType)[0] AS Fix
    FROM HostVersion

  LET CUKB = SELECT *, KBsIn(K=Fix.KB || "")[0] AS FixKB
    FROM CUFix

  LET CUState = SELECT *,
      if(condition=NOT Fix,
         then="Unknown: build not in the fixed build table",
      else=if(condition=Fix.Listed = "N",
         then=if(condition=OSUBR >= int(int=Fix.FixedUBR),
                 then="Unconfirmed: December 2026 update installed, but this OS is not in Microsoft's affected list",
                 else="Unconfirmed: below the December 2026 update, and this OS is not in Microsoft's affected list"),
      else=if(condition=OSUBR >= int(int=Fix.FixedUBR),
         then="Patched",
         else="VULNERABLE: below fixed build"))) AS BuildState,
      NeedsReboot(Pending=Pending, Boot=Boot, KB=FixKB) AS RebootNeeded
    FROM CUKB

  LET HttpSysRows = SELECT ProductName, InstallationType, OSBuild, OSUBR,
      Fix.FixedUBR AS FixedUBR,
      Fix.KB AS KB,
      parse_pe(file=expand(path=HttpSys)).VersionInformation.FileVersion AS HttpSysVersion,
      if(condition=RebootNeeded AND BuildState = "Patched",
         then="Patched on disk, NOT ACTIVE: reboot needed (the old HTTP.sys is still loaded)",
      else=if(condition=RebootNeeded AND FixKB.HotFixID AND Fix.Listed != "N",
         then="Fix installed, NOT ACTIVE: reboot needed (the old HTTP.sys is still loaded)",
         else=BuildState)) AS PatchState,
      RebootNeeded,
      RebootText(Pending=Pending, Boot=Boot, KB=FixKB,
                 Fixed=BuildState = "Patched") AS RebootState,
      Pending AS RebootPending,
      Boot AS LastBoot,
      FixKB.HotFixID AS FixKBInstalled,
      FixKB.InstalledOn AS FixInstalledOn
    FROM CUState

sources:
  - name: Summary
    query: |
      LET W3SVC <= SELECT State, StartMode
        FROM wmi(query="SELECT State, StartMode FROM Win32_Service WHERE Name='W3SVC'")

      LET Managed <= SELECT * FROM ManagedPools WHERE ManagedCode

      LET UsedManaged <= SELECT * FROM Apps WHERE AppPool IN Managed.Pool

      LET Privileged <= SELECT Pool + " (" + IdentityType + ")" AS Pool
        FROM Managed
        WHERE IdentityType =~ PrivilegedIdentityRegex

      LET WebDlls <= SELECT * FROM SystemWebRows

      LET WebStates <= WebDlls.NemesIISPatchState

      LET OOB <= SELECT * FROM IISPatchRows

      LET CU <= SELECT * FROM HttpSysRows

      -- Distinct System.Web.dll versions, without the "built by" suffix
      LET WebVersions <= SELECT regex_replace(source=FileVersion, re='''\s.*$''', replace="") AS V
        FROM WebDlls
        GROUP BY V

      -- Fixed System.Web.dll build for each installed 4.x branch
      LET WebFixedRaw <= SELECT parse_string_with_regex(string=NemesIISPatchState,
             regex='''(?:fixed build|below) (?P<F>[0-9][0-9.]*[0-9])''').F AS F
        FROM WebDlls

      LET WebFixed <= SELECT F FROM WebFixedRaw WHERE F GROUP BY F

      -- FixedUBR comes from a CSV parameter as a number: str() it before
      -- joining it to a string (string + number is NULL)
      LET Info <= SELECT
          len(list=W3SVC) > 0 AS IISInstalled,
          W3SVC[0].State AS W3SVCState,
          W3SVC[0].StartMode AS W3SVCStartMode,
          len(list=Managed) AS ManagedAppPools,
          len(list=UsedManaged) AS ManagedApplications,
          len(list=Carriers) > 0 AS CarrierPresent,
          Privileged.Pool AS PrivilegedPools,
          { SELECT Site, AppPath, PhysicalPath FROM Apps
            WHERE PhysicalPath =~ ProductRegex OR Site =~ ProductRegex } AS KnownProducts,
          SiteB.Bindings AS Bindings,
          OOB[0].OSBuild + "." + str(str=OOB[0].OSUBR) AS OSBuild,
          -- NemesIIS from the 4.x System.Web.dll copies: the 3.5 runtime has
          -- no single fixed build (see Framework)
          if(condition=filter(list=WebStates, regex="^VULNERABLE"),
             then="VULNERABLE: System.Web.dll below the fixed build",
          else=if(condition=filter(list=WebStates, regex="^Patched"),
             then="Patched" + if(condition=filter(list=WebStates, regex="^3\\.5 runtime"),
                                  then=" (3.5 runtime also present: check Framework)", else=""),
          else=if(condition=WebStates,
             then="Review: no 4.x System.Web.dll with a known fixed build (see Framework)",
             else="Unknown: no System.Web.dll found"))) AS NemesIISPatch,
          join(sep=", ", array=WebVersions.V) AS SystemWebVersions,
          join(sep=", ", array=WebFixed.F) AS NemesIISFixedVersion,
          CU[0].PatchState AS IIS2BleedPatch,
          CU[0].KB AS IIS2BleedFixKB,
          if(condition=CU[0].KB,
             then=CU[0].OSBuild + "." + str(str=CU[0].FixedUBR)) AS IIS2BleedFixedBuild,
          CU[0].HttpSysVersion AS HttpSysVersion,
          OOB[0].PatchState AS CVE_2026_105519_Patch,
          OOB[0].KB AS CVE_2026_105519_FixKB,
          if(condition=OOB[0].KB,
             then=OOB[0].OSBuild + "." + str(str=OOB[0].FixedUBR)) AS CVE_2026_105519_FixedBuild,
          OOB[0].LastBoot AS LastBoot,
          OOB[0].RebootPending AS RebootPending
        FROM scope()

      SELECT *,
          if(condition=NOT IISInstalled, then="Not exposed: IIS (W3SVC) not installed",
          else=if(condition=ManagedApplications = 0,
                  then="Low: IIS present, no application mapped to a managed (.NET CLR) pool",
          else=if(condition=W3SVCState != "Running",
                  then="Low: classic ASP.NET configured but W3SVC not running",
          else=if(condition=NemesIISPatch =~ "^VULNERABLE",
                  then="EXPOSED: classic ASP.NET served and System.Web.dll below the fixed build",
          else=if(condition=NemesIISPatch =~ "^Patched" AND RebootPending,
                  then="Patched on disk, reboot pending: classic ASP.NET served",
          else=if(condition=NemesIISPatch =~ "^Patched",
                  then="Patched: classic ASP.NET served, System.Web.dll at the fixed build",
          else=if(condition=CarrierPresent,
                  then="Exposed unless patched: classic ASP.NET served and WinSxS carrier present. Verify patch state (Framework / Hotfixes)",
                  else="Review: classic ASP.NET served, WinSxS carrier not found. Verify patch state"))))))) AS Exposure,
          if(condition=RebootPending,
             then="Reboot pending: installed updates (.NET Framework, IIS, HTTP.sys) are not active until restart",
             else="") AS RebootNote
      FROM Info

  - name: AppPools
    query: |
      SELECT Pool, ManagedCode, ManagedRuntimeVersion, PipelineMode,
             Enable32Bit, IdentityType, UserName,
             PoolApps(Pool=Pool).A AS Applications
      FROM ManagedPools

  - name: Sites
    query: |
      SELECT Site, SiteId, Bindings, AppPath, AppPool,
             { SELECT ManagedRuntimeVersion FROM ManagedPools
               WHERE Pool = AppPool LIMIT 1 } AS ManagedRuntimeVersion,
             { SELECT IdentityType FROM ManagedPools
               WHERE Pool = AppPool LIMIT 1 } AS IdentityType,
             PhysicalPath,
             PhysicalPath =~ ProductRegex OR Site =~ ProductRegex AS KnownProduct
      FROM Apps

  - name: Framework
    query: |
      LET Reg = SELECT Key.OSPath AS Source,
             Version, Release,
             "" AS FileVersion, "" AS FileBuildTime, "" AS NemesIISPatchState
        FROM read_reg_key(globs=[
          '''HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\NET Framework Setup\NDP\v4\Full''',
          '''HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\NET Framework Setup\NDP\v3.5'''])

      SELECT * FROM chain(a=Reg, b=SystemWebRows)

  - name: Carrier
    query: |
      SELECT OSPath, Size, Mtime, Btime,
             hash(path=OSPath).SHA256 AS SHA256
      FROM Carriers

  - name: WebConfig
    query: |
      LET Roots = SELECT Site, AppPath, AppPool, PhysicalPath
        FROM Apps WHERE PhysicalPath

      -- <location path="..."> blocks that hold a deny rule
      LET LocationDenies(D) = SELECT LocPath
        FROM parse_records_with_regex(accessor="data", file=D,
          regex='''(?s)<location\s[^>]*?path="(?P<LocPath>[^"]*)"[^>]*>(?P<LocBody>.*?)</location>''')
        WHERE LocBody =~ DenyRegex

      LET Raw = SELECT * FROM foreach(row=Roots, query={
          SELECT Site, AppPath, AppPool, OSPath, Mtime,
                 Attr(Data=parse_string_with_regex(string=Data,
                        regex='''(?s)<httpRuntime(?P<S>[^>]*)>''').S,
                      Name="targetFramework") AS HttpRuntimeTargetFramework,
                 Attr(Data=parse_string_with_regex(string=Data,
                        regex='''(?s)<compilation(?P<S>[^>]*)>''').S,
                      Name="targetFramework") AS CompilationTargetFramework,
                 Attr(Data=parse_string_with_regex(string=Data,
                        regex='''(?s)<compilation(?P<S>[^>]*)>''').S,
                      Name="tempDirectory") AS TempDirectory,
                 parse_string_with_regex(string=Data,
                        regex='''(?P<S>UseLegacyPathHandling[^;"<]*)''').S AS LegacyPathSwitch,
                 Data =~ '<machineKey[^>]*(validationKey|decryptionKey)="[0-9A-F]{16,}' AS StaticMachineKey,
                 Data =~ '''<authentication\s[^>]*mode\s*=\s*"Forms"''' AS FormsAuth,
                 parse_string_with_regex(string=Data,
                        regex='''<forms\s[^>]*loginUrl\s*=\s*"(?P<L>[^"]*)"''').L AS FormsLoginUrl,
                 regex_replace(source=Data, re='''(?s)<location\s.*?</location>''', replace="")
                   =~ DenyRegex AS RootDenyRule,
                 join(sep=",", array=LocationDenies(D=Data).LocPath) AS ProtectedLocations
          FROM foreach(
            row={ SELECT OSPath, Mtime FROM glob(globs="web.config", root=PhysicalPath) },
            query={ SELECT OSPath, Mtime,
                           read_file(filename=OSPath, length=4000000) AS Data
                    FROM scope() })
        })

      -- Legacy path handling is on by default for apps targeting < 4.6.2,
      -- including apps with no httpRuntime targetFramework.
      SELECT Site, AppPath, AppPool,
             if(condition=LegacyPathSwitch =~ "=\\s*false",
                then="Off: disabled by AppContext switch",
             else=if(condition=HttpRuntimeTargetFramework =~ "^(4\\.(6\\.[2-9]|[7-9])|[5-9])",
                then="Off by default (targets 4.6.2 or later) unless a switch enables it",
             else=if(condition=HttpRuntimeTargetFramework,
                then="On: targets a framework older than 4.6.2",
                else="On: no httpRuntime targetFramework (legacy default)"))) AS LegacyPathHandling,
             HttpRuntimeTargetFramework, CompilationTargetFramework,
             LegacyPathSwitch,
             if(condition=TempDirectory, then=TempDirectory,
                else="Default (Temporary ASP.NET Files)") AS TempDirectory,
             StaticMachineKey,
             if(condition=FormsAuth AND (RootDenyRule OR ProtectedLocations),
                then="Precondition met in this file: Forms auth with access restrictions",
             else=if(condition=RootDenyRule OR ProtectedLocations,
                then="Access restrictions: Forms auth may be set in a parent config",
             else=if(condition=FormsAuth,
                then="Forms auth, no deny rules in this file",
                else=""))) AS CVE_2026_105519,
             FormsAuth, FormsLoginUrl, RootDenyRule, ProtectedLocations,
             Mtime, OSPath
      FROM Raw

  - name: Hotfixes
    query: |
      SELECT HotFixID, Description, InstalledOn, InstalledBy
      FROM wmi(query="SELECT HotFixID, Description, InstalledOn, InstalledBy FROM Win32_QuickFixEngineering")

  - name: IISPatch
    query: |
      SELECT * FROM IISPatchRows

  - name: HttpSysPatch
    query: |
      SELECT * FROM HttpSysRows

  - name: HttpProtocols
    query: |
      LET W3SVC <= SELECT State FROM wmi(
          query="SELECT State FROM Win32_Service WHERE Name='W3SVC'")

      LET Build <= SELECT int(int=CurrentBuildNumber) AS B
        FROM read_reg_key(globs='''HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows NT\CurrentVersion''')

      LET Vals = SELECT EnableHttp2Tls, EnableHttp2Cleartext, EnableHttp3,
             EnableHttp2Tls = 0 AND EnableHttp2Cleartext = 0 AS Http2Off,
             EnableHttp3 = 0 OR (Build[0].B < 20348 AND NOT EnableHttp3 = 1) AS Http3Off
        FROM read_reg_key(globs='''HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\HTTP\Parameters''')

      SELECT W3SVC[0].State AS W3SVCState,
             if(condition=Http2Off, then="Disabled by registry",
                else="Enabled (OS default: values not set to 0)") AS Http2,
             if(condition=EnableHttp3 = 0, then="Disabled by registry",
             else=if(condition=EnableHttp3 = 1, then="Enabled by registry",
             else=if(condition=Build[0].B < 20348,
                     then="Not available (HTTP/3 needs Server 2022 or later)",
                     else="Not set (OS default)"))) AS Http3,
             if(condition=Http2Off AND Http3Off, then=TRUE, else=FALSE) AS MitigationApplied,
             if(condition=Http2Off AND Http3Off,
                then="HTTP/2 and HTTP/3 off: interim mitigation in place (needs a reboot to take effect)",
                else="No mitigation: exposure depends on HttpSysPatch") AS Assessment,
             EnableHttp2Tls, EnableHttp2Cleartext, EnableHttp3
      FROM Vals

  - name: ShortNames
    query: |
      -- Volume policy for creating 8.3 names
      LET Policy <= SELECT NtfsDisable8dot3NameCreation AS V
        FROM read_reg_key(globs='''HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\FileSystem''')

      LET PolicyMeaning <= if(condition=Policy[0].V = 0,
             then="0: 8.3 names created on all volumes",
          else=if(condition=Policy[0].V = 1,
             then="1: creation disabled on all volumes (existing short names remain)",
          else=if(condition=Policy[0].V = 2,
             then="2: per volume setting (default)",
          else=if(condition=Policy[0].V = 3,
             then="3: creation disabled except on the system volume",
             else="Not set"))))

      -- Every web.config under an IIS physical path, plus the extra globs
      LET Roots <= SELECT expand(path=P) AS Root
        FROM parse_records_with_regex(
          file=expand(path=AppHostConfig),
          regex='''physicalPath="(?P<P>[^"]+)"''')
        GROUP BY P

      LET FromSites = SELECT * FROM foreach(row=Roots, query={
          SELECT OSPath, Size, Mtime
          FROM glob(globs=["web.config", "**3/web.config"], root=Root)
        })

      LET DriveGlobs <= SELECT DeviceID + '\\inetpub\\**\\web.config' AS G
        FROM wmi(query="SELECT DeviceID FROM Win32_LogicalDisk WHERE DriveType = 3")

      LET WebConfigGlobList <= split(string=expand(path=ExtraWebConfigGlobs), sep_string=",") +
          if(condition=SearchAllDrives, then=DriveGlobs.G, else=[])

      LET FromGlobs = SELECT OSPath, Size, Mtime
        FROM glob(globs=WebConfigGlobList)

      LET Configs = SELECT OSPath, Size, Mtime
        FROM chain(a=FromSites, b=FromGlobs)
        GROUP BY OSPath

      -- Test whether the file answers to an 8.3 name: the OS resolves the
      -- short path only if the file really has one. Size must match so a
      -- neighbouring web.config.bak is not mistaken for it.
      LET Candidates <= SELECT _value AS ShortName
        FROM foreach(row=["WEB~1.CON", "WEB~2.CON", "WEB~3.CON", "WEB~4.CON"])

      LET ShortFor(Dir, FileSize) = SELECT * FROM foreach(row=Candidates, query={
          SELECT ShortName
          FROM stat(filename=Dir + ShortName)
          WHERE Size = FileSize
        })
        LIMIT 1

      LET Checked = SELECT OSPath, Size, Mtime,
             ShortFor(Dir=regex_replace(source=str(str=OSPath), re='''[^\\]+$''', replace=""),
                      FileSize=Size)[0].ShortName AS ShortName,
             read_file(filename=OSPath, length=4000000)
                =~ '''<machineKey[^>]*(validationKey|decryptionKey)\s*=\s*"[0-9A-F]{16,}''' AS ExplicitMachineKey
        FROM Configs

      SELECT OSPath,
             if(condition=ShortName, then=TRUE, else=FALSE) AS HasShortName,
             ShortName,
             ExplicitMachineKey,
             if(condition=ShortName AND ExplicitMachineKey,
                then="High: reachable by short name and holds an explicit machineKey",
             else=if(condition=ShortName,
                then="Low: reachable by short name, no explicit machineKey (other secrets may still be present)",
             else=if(condition=ExplicitMachineKey,
                then="Low: explicit machineKey but no short name found (WEB~1 to WEB~4 tested)",
                else="None: no short name found and no explicit machineKey"))) AS LeakExposure,
             PolicyMeaning AS ShortNamePolicy,
             Size, Mtime
      FROM Checked

  - name: MachineKeys
    query: |
      LET Roots <= SELECT expand(path=P) AS Root
        FROM parse_records_with_regex(
          file=expand(path=AppHostConfig),
          regex='''physicalPath="(?P<P>[^"]+)"''')
        GROUP BY P

      LET FromSites = SELECT * FROM foreach(row=Roots, query={
          SELECT OSPath, Size, Mtime
          FROM glob(globs=["web.config", "**3/web.config"], root=Root)
        })

      LET DriveGlobs <= SELECT DeviceID + '\\inetpub\\**\\web.config' AS G
        FROM wmi(query="SELECT DeviceID FROM Win32_LogicalDisk WHERE DriveType = 3")

      LET WebConfigGlobList <= split(string=expand(path=ExtraWebConfigGlobs), sep_string=",") +
          if(condition=SearchAllDrives, then=DriveGlobs.G, else=[])

      LET FromGlobs = SELECT OSPath, Size, Mtime
        FROM glob(globs=WebConfigGlobList)

      LET Configs = SELECT OSPath, Size, Mtime,
             read_file(filename=OSPath, length=4000000) AS Data
        FROM chain(a=FromSites, b=FromGlobs)
        GROUP BY OSPath

      SELECT OSPath, Size, Mtime,
             Data =~ '''<machineKey[^>]*(validationKey|decryptionKey)\s*=\s*"[0-9A-F]{16,}''' AS ExplicitMachineKey,
             Data =~ '''<machineKey[^>]*configSource\s*=''' AS MachineKeyInSplitConfig,
             Data =~ '''<connectionStrings''' AS HasConnectionStrings,
             Data =~ '''runAllManagedModulesForAllRequests\s*=\s*"true"''' AS RunAllManagedModules
      FROM Configs
````



