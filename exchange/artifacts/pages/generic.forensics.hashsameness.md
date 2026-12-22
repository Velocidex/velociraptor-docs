# Generic.Forensics.HashSameness

Checks, on the endpoint, whether files still match the digests recorded
when they were acquired (sameness of digital evidence).

Each row of `Manifest` holds a path and the hexadecimal digest recorded at
acquisition. The algorithm is inferred from the digest length (32
hexadecimal characters for MD5, 40 for SHA-1, 64 for SHA-256), the file is
hashed with that algorithm and the outcome follows the published decision
rule BYTEN:PC-001 v1.1.0:

* `BYTEN:RL-001`: the digests are equal. MD5 and SHA-1 results are flagged
  in `WeakAlgorithm`, because practical collisions are known for both.
* `BYTEN:RL-003`: the digests differ under the same algorithm.

Rows that cannot be compared are reported with `Outcome` set to
`NOT_EVALUATED` and a `Reason`: digests of 56, 96 or 128 hexadecimal
characters (SHA-224, SHA-384 and SHA-512 are not offered by `hash()`),
malformed digests, missing or unreadable files and files larger than
`MaxSize`.

Recorded digests are normalized as in the rule: surrounding whitespace and
a leading `0x` are removed and letters are lowercased.

Equal digests are a necessary, not a sufficient, condition of an intact
chain of custody. The output is a triage finding and does not replace a
forensic examination.


---

````yaml
name: Generic.Forensics.HashSameness
author: Cicero Agustinho - BYTEN Forensic Intelligence
description: |
  Checks, on the endpoint, whether files still match the digests recorded
  when they were acquired (sameness of digital evidence).

  Each row of `Manifest` holds a path and the hexadecimal digest recorded at
  acquisition. The algorithm is inferred from the digest length (32
  hexadecimal characters for MD5, 40 for SHA-1, 64 for SHA-256), the file is
  hashed with that algorithm and the outcome follows the published decision
  rule BYTEN:PC-001 v1.1.0:

  * `BYTEN:RL-001`: the digests are equal. MD5 and SHA-1 results are flagged
    in `WeakAlgorithm`, because practical collisions are known for both.
  * `BYTEN:RL-003`: the digests differ under the same algorithm.

  Rows that cannot be compared are reported with `Outcome` set to
  `NOT_EVALUATED` and a `Reason`: digests of 56, 96 or 128 hexadecimal
  characters (SHA-224, SHA-384 and SHA-512 are not offered by `hash()`),
  malformed digests, missing or unreadable files and files larger than
  `MaxSize`.

  Recorded digests are normalized as in the rule: surrounding whitespace and
  a leading `0x` are removed and letters are lowercased.

  Equal digests are a necessary, not a sufficient, condition of an intact
  chain of custody. The output is a triage finding and does not replace a
  forensic examination.

reference:
  - https://byten.com.br/verificador-admissibilidade
  - https://github.com/CiceroAgustinho/byten-verify

type: CLIENT

resources:
  timeout: 7200

parameters:
  - name: Manifest
    type: csv
    description: Acquisition manifest with the columns Path and Hash.
    default: |
      Path,Hash
  - name: Accessor
    description: Accessor used to read the files (for example auto, file or ntfs).
    default: auto
  - name: MaxSize
    type: int
    description: Largest file size, in bytes, that will be hashed (default 100 GiB).
    default: 107374182400

sources:
  - query: |
      LET Normalized = SELECT Path,
             regex_replace(
               source=lowcase(string=regex_replace(source=Hash, re='''^\s+|\s+$''', replace="")),
               re='''^0x''', replace="") AS Recorded
        FROM Manifest

      LET Classified = SELECT Path, Recorded,
             if(condition=Recorded =~ '''^[0-9a-f]{32}$''', then="MD5",
               else=if(condition=Recorded =~ '''^[0-9a-f]{40}$''', then="SHA1",
               else=if(condition=Recorded =~ '''^[0-9a-f]{64}$''', then="SHA256",
               else=if(condition=Recorded =~ '''^([0-9a-f]{56}|[0-9a-f]{96}|[0-9a-f]{128})$''',
                       then="UNSUPPORTED", else="INVALID")))) AS Algorithm
        FROM Normalized

      LET Checked = SELECT Path, Recorded, Algorithm,
             stat(filename=Path, accessor=Accessor) AS Info
        FROM Classified

      LET Hashed = SELECT Path, Recorded, Algorithm, Info,
             if(condition=Info.Name AND Algorithm =~ '''^(MD5|SHA1|SHA256)$''' AND Info.Size <= MaxSize,
                then=get(item=hash(path=Path, accessor=Accessor, hashselect=Algorithm, max_size=MaxSize),
                         field=Algorithm)) AS Computed
        FROM Checked

      SELECT Path,
             Algorithm,
             Recorded AS RecordedHash,
             Computed AS ComputedHash,
             Info.Size AS Size,
             "BYTEN:PC-001 v1.1.0" AS Rule,
             if(condition=Computed,
                then=if(condition=Computed = Recorded, then="BYTEN:RL-001", else="BYTEN:RL-003"),
                else="NOT_EVALUATED") AS Outcome,
             if(condition=Computed, then="",
               else=if(condition=Algorithm = "INVALID", then="digest is not hexadecimal of a known length",
               else=if(condition=Algorithm = "UNSUPPORTED", then="SHA-224, SHA-384 and SHA-512 are not offered by hash()",
               else=if(condition=NOT Info.Name, then="file not found or not readable",
               else=if(condition=Info.Size > MaxSize, then="file larger than MaxSize",
               else="digest not computed"))))) AS Reason,
             Computed AND Computed = Recorded AND Algorithm =~ '''^(MD5|SHA1)$''' AS WeakAlgorithm
      FROM Hashed
````



