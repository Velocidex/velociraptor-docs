# Generic.Forensics.StarShieldLevelDB

Performs strictly read-only offline triage and historical record recovery on
Chromium and Electron (`Chrome`, `Edge`, `Brave`, `Microsoft Teams`, `Slack`,
and browser extensions) LevelDB directories (`.log` WAL, Snappy `.ldb`
`SSTable` blocks, and `MANIFEST` `VersionEdit` logs), as well as container
revision pre-screening on disputed `PDF`, `PNG`, and `JPEG` files using the
reproducible single-file `starshield.pyz` (`v0.4.1`, zero third-party
dependencies, `Python >= 3.10` standard library only).

### How this complements built-in `leveldb()` and `SQLiteHunter`

- **Zero-write crash and tombstone recovery**: Never acquires `LOCK` or
  replays write-ahead logs. Enforces masked `Castagnoli` `CRC32C` verification
  across 32 KiB `.log` frames and pure-Python Snappy (`0x01`) `.ldb` blocks,
  reconciling `LIVE_ACTIVE`, `UI_SOFT_DELETED`, `LIVENESS_INDETERMINATE`
  (when `CURRENT` is missing after an unclean shutdown), and
  `TOMBSTONED_HISTORICAL_RECOVERED` overwritten sequence entries.
- **Container revision and syntax pre-screening**: In `inspect-pdf` and
  `inspect-image` modes, inspects `ISO 32000` incremental save revisions
  (`%%EOF`, `xref`, compressed `/ObjStm` metadata streams) and `RFC 2083`
  `PNG` (`iCCP`) / `ISO 10918` `JPEG` (`APP2` and `8BIM`) structures
  alongside deterministic check-digit syntax verification (`ISO 13616`
  `IBAN` `Mod-97`, `ISO/IEC 7812` `Luhn`, `ISO 9362` `SWIFT/BIC`) for
  Business Email Compromise (`BEC`) pre-screening.
- **Privacy-by-default airlock and bounded transport**: Executes in ephemeral
  per-run `HMAC-SHA256` masked mode by default (`UnredactedLabMode = false`),
  replacing raw `TargetPath` values with per-run `HMAC-SHA256` tokens,
  suppressing exact `TargetMtime` timestamps and raw OS `Stderr` strings, and
  withholding plaintext message bodies and raw identifiers unless explicitly
  enabled in an isolated forensic lab. Large record lists are bounded by
  `MaxRecordsPerTarget` (and an `8 MB` compact JSON transport ceiling) with
  explicit `OutputTruncated` signaling so oversized stores never corrupt JSON
  deserialization.

### Endpoint requirement

Requires a local `Python >= 3.10` interpreter (`python3` on Linux/macOS or
`python.exe` on Windows). Runs in Python isolated mode (`-I`) with zero
external packages or C extensions.


---

````yaml
name: Generic.Forensics.StarShieldLevelDB
author: Ziqi Xiao - @Ziqi
description: |
  Performs strictly read-only offline triage and historical record recovery on
  Chromium and Electron (`Chrome`, `Edge`, `Brave`, `Microsoft Teams`, `Slack`,
  and browser extensions) LevelDB directories (`.log` WAL, Snappy `.ldb`
  `SSTable` blocks, and `MANIFEST` `VersionEdit` logs), as well as container
  revision pre-screening on disputed `PDF`, `PNG`, and `JPEG` files using the
  reproducible single-file `starshield.pyz` (`v0.4.1`, zero third-party
  dependencies, `Python >= 3.10` standard library only).

  ### How this complements built-in `leveldb()` and `SQLiteHunter`

  - **Zero-write crash and tombstone recovery**: Never acquires `LOCK` or
    replays write-ahead logs. Enforces masked `Castagnoli` `CRC32C` verification
    across 32 KiB `.log` frames and pure-Python Snappy (`0x01`) `.ldb` blocks,
    reconciling `LIVE_ACTIVE`, `UI_SOFT_DELETED`, `LIVENESS_INDETERMINATE`
    (when `CURRENT` is missing after an unclean shutdown), and
    `TOMBSTONED_HISTORICAL_RECOVERED` overwritten sequence entries.
  - **Container revision and syntax pre-screening**: In `inspect-pdf` and
    `inspect-image` modes, inspects `ISO 32000` incremental save revisions
    (`%%EOF`, `xref`, compressed `/ObjStm` metadata streams) and `RFC 2083`
    `PNG` (`iCCP`) / `ISO 10918` `JPEG` (`APP2` and `8BIM`) structures
    alongside deterministic check-digit syntax verification (`ISO 13616`
    `IBAN` `Mod-97`, `ISO/IEC 7812` `Luhn`, `ISO 9362` `SWIFT/BIC`) for
    Business Email Compromise (`BEC`) pre-screening.
  - **Privacy-by-default airlock and bounded transport**: Executes in ephemeral
    per-run `HMAC-SHA256` masked mode by default (`UnredactedLabMode = false`),
    replacing raw `TargetPath` values with per-run `HMAC-SHA256` tokens,
    suppressing exact `TargetMtime` timestamps and raw OS `Stderr` strings, and
    withholding plaintext message bodies and raw identifiers unless explicitly
    enabled in an isolated forensic lab. Large record lists are bounded by
    `MaxRecordsPerTarget` (and an `8 MB` compact JSON transport ceiling) with
    explicit `OutputTruncated` signaling so oversized stores never corrupt JSON
    deserialization.

  ### Endpoint requirement

  Requires a local `Python >= 3.10` interpreter (`python3` on Linux/macOS or
  `python.exe` on Windows). Runs in Python isolated mode (`-I`) with zero
  external packages or C extensions.

reference:
  - https://github.com/Ziqi/starshield-forensics
  - https://ziqi.github.io/starshield/
  - https://doi.org/10.5281/zenodo.24145804

type: CLIENT

required_permissions:
  - EXECVE

tools:
  - name: StarShieldPyz
    url: https://github.com/Ziqi/starshield-forensics/releases/download/v0.4.1/starshield.pyz
    expected_hash: 657a8407fab85c7939f6cc9e399b68a09c9d9f9b978b260808261ea370718830
    version: 0.4.1
    serve_locally: true

precondition:
  SELECT OS FROM info() WHERE OS =~ 'windows|linux|darwin'

parameters:
  - name: TargetGlob
    type: string
    default: ""
    description: |
      Glob pattern matching target LevelDB directories (or `.pdf`/`.png`/`.jpg`
      files when using `inspect-pdf` or `inspect-image`). Leave empty to scan
      standard `Chrome`, `Edge`, `Brave`, `Teams`, and `Slack` `Local Storage`
      `leveldb` directories for the host OS.
  - name: CommandMode
    type: choices
    default: precheck
    choices:
      - precheck
      - parse-leveldb-store
      - inspect-pdf
      - inspect-image
    description: |
      `precheck` emits a zero-PII `GO`/`PARTIAL`/`NO_GO` storage feasibility
      manifest; `parse-leveldb-store` carves live and deleted (tombstone) `.log`/`.ldb`
      records; `inspect-pdf` and `inspect-image` inspect container structure.
  - name: SchemaMode
    type: choices
    default: auto
    choices:
      - auto
      - chatsvc
      - generic-json
    description: |
      Schema filter used when `CommandMode` is `parse-leveldb-store` (`auto`,
      `chatsvc`, or `generic-json` to include `LocalStorage` key-value slices).
  - name: MaxSizeMB
    type: int
    default: 16
    description: |
      Maximum per-file read bound in MiB enforced by `starshield` (clamped to
      `1..64`).
  - name: MaxRecordsPerTarget
    type: int
    default: 250
    description: |
      Maximum carved records or corrupted-frame diagnostics returned per target
      in `parse-leveldb-store` mode (clamped to `1..5000`) to guarantee bounded
      JSON transport without truncation errors. Aggregate totals remain exact.
  - name: PythonBinary
    type: string
    default: ""
    description: |
      Optional explicit path to `Python >= 3.10`. When empty, defaults to
      `python.exe` on Windows and `python3` on Linux/macOS.
  - name: UnredactedLabMode
    type: bool
    default: false
    description: |
      Keep `false` (default) to enforce per-run `HMAC-SHA256` pseudonymization
      across content, `TargetPath`, and `Stderr`. Set `true` only inside
      isolated forensic labs.

sources:
  - query: |
      LET os_info <= SELECT OS FROM info()

      LET py_bin <= if(
        condition=PythonBinary != "",
        then=PythonBinary,
        else=if(
          condition=os_info[0].OS = "windows",
          then="python.exe",
          else="python3"))

      LET effective_max_mb <= if(
        condition=MaxSizeMB < 1,
        then=1,
        else=if(
          condition=MaxSizeMB > 64,
          then=64,
          else=MaxSizeMB))

      LET effective_max_records <= if(
        condition=MaxRecordsPerTarget < 1,
        then=1,
        else=if(
          condition=MaxRecordsPerTarget > 5000,
          then=5000,
          else=MaxRecordsPerTarget))

      LET execve_max_bytes <= 10000000

      LET default_globs <= if(
        condition=os_info[0].OS = "windows",
        then=[
          "C:/Users/*/AppData/Local/Google/Chrome/User Data/*/Local Storage/leveldb",
          "C:/Users/*/AppData/Local/Microsoft/Edge/User Data/*/Local Storage/leveldb",
          "C:/Users/*/AppData/Local/BraveSoftware/Brave-Browser/User Data/*/Local Storage/leveldb",
          "C:/Users/*/AppData/Roaming/Slack/Local Storage/leveldb",
          "C:/Users/*/AppData/Roaming/Microsoft/Teams/Local Storage/leveldb",
          "C:/Users/*/AppData/Local/Packages/MSTeams_*/LocalCache/Microsoft/MSTeams/EBWebView/*/Local Storage/leveldb"
        ],
        else=if(
          condition=os_info[0].OS = "darwin",
          then=[
            "/Users/*/Library/Application Support/Google/Chrome/*/Local Storage/leveldb",
            "/Users/*/Library/Application Support/Microsoft Edge/*/Local Storage/leveldb",
            "/Users/*/Library/Application Support/BraveSoftware/Brave-Browser/*/Local Storage/leveldb",
            "/Users/*/Library/Application Support/Slack/Local Storage/leveldb",
            "/Users/*/Library/Application Support/Microsoft/Teams/Local Storage/leveldb"
          ],
          else=[
            "/home/*/.config/google-chrome/*/Local Storage/leveldb",
            "/home/*/.config/chromium/*/Local Storage/leveldb",
            "/home/*/.config/BraveSoftware/Brave-Browser/*/Local Storage/leveldb",
            "/home/*/.config/Slack/Local Storage/leveldb",
            "/home/*/.config/Microsoft/Microsoft Teams/Local Storage/leveldb"
          ]))

      LET effective_globs <= if(
        condition=TargetGlob != "",
        then=TargetGlob,
        else=default_globs)

      LET tool_bin <= SELECT FullPath
        FROM Artifact.Generic.Utils.FetchBinary(
          ToolName="StarShieldPyz",
          IsExecutable=FALSE,
          SleepDuration=0)

      LET targets = SELECT OSPath, Mtime
        FROM glob(globs=effective_globs)

      LET detect_app(p) = if(
        condition=p =~ "(?i)Brave-Browser",
        then="Brave",
        else=if(
          condition=p =~ "(?i)Microsoft[\\\\/ ]Edge",
          then="Edge",
          else=if(
            condition=p =~ "(?i)(MSTeams|Microsoft[\\\\/]Teams|Microsoft Teams)",
            then="Teams",
            else=if(
              condition=p =~ "(?i)[\\\\/]Slack[\\\\/]",
              then="Slack",
              else=if(
                condition=p =~ "(?i)(Google[\\\\/]Chrome|google-chrome)",
                then="Chrome",
                else=if(
                  condition=p =~ "(?i)[\\\\/]chromium[\\\\/]",
                  then="Chromium",
                  else="CustomTarget"))))))

      LET py_bridge <= '''
      import hashlib, hmac, io, json, os, pathlib, platform, secrets, sys
      if sys.version_info < (3, 10):
          sys.stderr.write("[SAFE_DIAG:PYTHON_310_PLUS_REQUIRED]\n")
          raise SystemExit(3)
      pyz_path, max_rec_s, unredacted_s, target_path = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[-1]
      cli_args = sys.argv[4:]
      unredacted = (unredacted_s == "1")
      max_rec = int(max_rec_s)
      expected = "657a8407fab85c7939f6cc9e399b68a09c9d9f9b978b260808261ea370718830"
      if hashlib.sha256(pathlib.Path(pyz_path).read_bytes()).hexdigest() != expected:
          sys.stderr.write("[SAFE_DIAG:PYZ_SHA256_MISMATCH]\n")
          raise SystemExit(4)
      sys.path.insert(0, pyz_path)
      import starshield
      from starshield.cli import dumps_strict_json, main as starshield_main
      out_buf, err_buf = io.StringIO(), io.StringIO()
      orig_out, orig_err = sys.stdout, sys.stderr
      rc = 2
      try:
          sys.stdout, sys.stderr = out_buf, err_buf
          try:
              rc = int(starshield_main(cli_args))
          except SystemExit as exc:
              rc = exc.code if isinstance(exc.code, int) else 2
      finally:
          sys.stdout, sys.stderr = orig_out, orig_err
      if rc != 0 or not out_buf.getvalue().strip():
          if unredacted and err_buf.getvalue().strip():
              sys.stderr.write(err_buf.getvalue())
          else:
              sys.stderr.write("[SAFE_DIAG:STARSHIELD_CLI_NONZERO]\n")
          raise SystemExit(rc if rc != 0 else 2)
      report = json.loads(out_buf.getvalue())
      truncated = False
      byte_cap_applied = False
      for sec in list(report.values()):
          if isinstance(sec, dict):
              for lk, tk in (("recovered_records", "recovered_records_truncated"), ("corrupted_blocks_or_frames", "corrupted_blocks_or_frames_truncated")):
                  arr = sec.get(lk)
                  if isinstance(arr, list) and len(arr) > max_rec:
                      sec[lk] = arr[:max_rec]
                      sec[tk] = True
                      truncated = True
              for k, v in list(sec.items()):
                  if isinstance(v, list) and len(v) > max_rec:
                      sec[k] = v[:max_rec]
                      truncated = True
      path_label = target_path if unredacted else "[REDACTED_PATH_HMAC:" + hmac.new(secrets.token_bytes(32), os.fsencode(target_path), hashlib.sha256).hexdigest()[:16] + "]"
      def make_payload(rep, trunc, bcap):
          env = {
              "target_path_label": path_label,
              "runtime_provenance": {
                  "python_version": platform.python_version(),
                  "starshield_version": starshield.__version__,
                  "max_records_per_target": max_rec,
                  "output_truncated": trunc,
                  "byte_cap_applied": bcap,
              },
              "report": rep,
          }
          return dumps_strict_json(env, indent=None)
      HARD_CAP = 8000000
      payload = make_payload(report, truncated, byte_cap_applied)
      while len(payload.encode("utf-8")) > HARD_CAP:
          shrunk = False
          for sec in list(report.values()):
              if isinstance(sec, dict):
                  for k, v in list(sec.items()):
                      if isinstance(v, list) and len(v) > 0:
                          new_len = len(v) // 2
                          sec[k] = v[:new_len]
                          if k == "recovered_records":
                              sec["recovered_records_truncated"] = True
                          elif k == "corrupted_blocks_or_frames":
                              sec["corrupted_blocks_or_frames_truncated"] = True
                          shrunk = True
          truncated = True
          byte_cap_applied = True
          if not shrunk:
              report = {"summary_only": True, "truncation_notice": "Single scalar exceeded 8 MB transport ceiling"}
              payload = make_payload(report, True, True)
              break
          payload = make_payload(report, truncated, byte_cap_applied)
      sys.stdout.write(payload)
      '''

      LET build_argv(pyz_path, target_path) = filter(
        list=[
          py_bin,
          "-I",
          "-c",
          py_bridge,
          pyz_path,
          format(format="%d", args=[effective_max_records]),
          if(condition=UnredactedLabMode, then="1", else="0"),
          "--max-mb",
          format(format="%d", args=[effective_max_mb]),
          if(condition=UnredactedLabMode, then="--unredacted", else=""),
          CommandMode,
          if(condition=CommandMode = "parse-leveldb-store", then="--schema", else=""),
          if(condition=CommandMode = "parse-leveldb-store", then=SchemaMode, else=""),
          "--",
          target_path
        ],
        regex="(?s).+")

      LET raw_runs = SELECT
        OSPath,
        Mtime,
        detect_app(p=OSPath) AS DetectedApplication,
        ReturnCode,
        Stdout,
        Stderr,
        len(list=Stdout) >= execve_max_bytes AS TransportCeilingHit,
        if(
          condition=Stdout != "" AND len(list=Stdout) < execve_max_bytes,
          then=parse_json(data=Stdout),
          else=NULL) AS Envelope
      FROM foreach(
        row=tool_bin,
        query={
          SELECT OSPath, Mtime, ReturnCode, Stdout, Stderr
          FROM foreach(
            row=targets,
            query={
              SELECT OSPath, Mtime, ReturnCode, Stdout, Stderr
              FROM execve(
                argv=build_argv(pyz_path=FullPath, target_path=OSPath),
                length=execve_max_bytes)
            })
        })

      SELECT
        if(
          condition=UnredactedLabMode,
          then=OSPath,
          else=Envelope.target_path_label || "[REDACTED_TARGET_PATH]") AS TargetPath,
        DetectedApplication,
        if(condition=UnredactedLabMode, then=Mtime, else=NULL) AS TargetMtime,
        CommandMode,
        UnredactedLabMode,
        effective_max_mb AS EffectiveMaxSizeMB,
        effective_max_records AS EffectiveMaxRecords,
        ReturnCode,
        if(
          condition=TransportCeilingHit,
          then=TRUE,
          else=Envelope.runtime_provenance.output_truncated || FALSE) AS OutputTruncated,
        Envelope.runtime_provenance.python_version AS PythonVersion,
        Envelope.runtime_provenance.starshield_version AS StarShieldVersion,
        Envelope.report AS TriageReport,
        if(
          condition=UnredactedLabMode,
          then=Stderr,
          else=if(
            condition=Stderr =~ "^\\[SAFE_DIAG:[A-Z0-9_]+\\]\\s*$",
            then=regex_replace(source=Stderr, re="\\s+$", replace=""),
            else=if(
              condition=ReturnCode = 0,
              then="",
              else="[SAFE_DIAG:SUBPROCESS_EXECUTION_FAILED]"))) AS Stderr
      FROM raw_runs
````



