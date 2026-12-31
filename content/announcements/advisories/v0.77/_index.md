---
title: "Release 0.77"
summary: |
   Velociraptor 0.77 CVE analysis.
description: |
   Velociraptor 0.77 CVE analysis.
weight: 80
date: 2026-08-09T00:00:00Z
no_edit: true
noTitle: false
no_children: true
no_menu: true
---

The Velociraptor project was lucky to receive a number of security
advisories recently. A number of talented and experienced security
researchers shared their findings and thorough reviews with our team.

## Fixed in release 0.77.6

### Permission check issues
* [CVE-2026-155410](CVE-2026-155410) starl() lets users without NETWORK make server-side HTTP requests (SSRF)
* [CVE-2026-155411](CVE-2026-155411) trace() exposes all orgs' recent queries and server logs without permission
* [CVE-2026-156985](CVE-2026-156985) A child-org administrator can re-share a root-owned secret with other orgs and users
* [CVE-2026-156986](CVE-2026-156986) Unicode bypasses the fs accessor deny list, exposing other orgs’ filestores
* [CVE-2026-156988](CVE-2026-156988) query() lets a child-org administrator act as a root administrator
* [CVE-2026-156989](CVE-2026-156989) timeline_add() lets a read-only user overwrite timelines

### Web security

* [CVE-2026-147839](CVE-2026-147839) Certs authenticator takes the username from any certificate in the client chain, not the certificate the client provided
* [CVE-2026-156984](CVE-2026-156984) Unauthenticated stored XSS in the /debug/ log viewer
* [CVE-2026-156987](CVE-2026-156987) http_client() error messages reveal an HTTP secret’s URL and parameters


## Fixed in release 0.77.5

### Permission check issues

* [CVE-2026-142704](CVE-2026-142704) `collect_client(org_id)` leaks another org's ACL policy into the caller's org, allowing cross-tenant privilege escalation)
* [CVE-2026-142705](CVE-2026-142705) Read-only API client can write and delete filestore files via FSWriteBuffer and FSDelete)
* [CVE-2026-147838](CVE-2026-147838) Mis-cased paths bypass the fs accessor deny list, exposing other orgs’ filestores and password hashes)
* [CVE-2026-148623](CVE-2026-148623) http_client() copies a secret’s headers, params and cookies into the caller’s variables, revealing values the user may only use)
* [CVE-2026-149145](CVE-2026-149145) Child-org administrator can impersonate an org admin and take over the root org)

### Stability issues

* [CVE-2026-148113](CVE-2026-148113) Any reader can crash the whole server process through SearchFile)

## Fixed in release 0.77.4

### Permission check issues

* [CVE-2026-129973](CVE-2026-129973) Velociraptor path traversal bypass of the native file-accessor sandbox
* [CVE-2026-132797](CVE-2026-132797) Velociraptor Child orgs can use secrets in root org unconditionally
* [CVE-2026-130319](CVE-2026-130319) Velociraptor multiple VQL plugins missing permission enforcement
* [CVE-2026-129965](CVE-2026-129965) Velociraptor query plugin allows cross-tenant information leak

### Web security

* [CVE-2026-123449](CVE-2026-123449) Velociraptor Reflected XSS in the artifact report error view


### Stability issues

* [CVE-2026-129964](CVE-2026-129964) Authenticated Velociraptor client can crash the frontend through malformed VQLResponse metadata
* [CVE-2026-129966](CVE-2026-129966) Velociraptor Server panic (DoS) via smb:// tool URL with a short password

## Fixed in release 0.77.3

This release fixed a number of authorization bugs:

* [CVE-2026-78413](./CVE-2026-78413) Velociraptor privilege escalation via SysmonLogForward client monitoring artifact
* [CVE-2026-78412](./CVE-2026-78412) WatchEvent API streams another organization's live events
* [CVE-2026-78411](./CVE-2026-78411) Velociraptor Server Metadata update with Insufficient Permission Check


## Fixed in release 0.77.2

We would like to extend our gratitude to the following researchers for
responsibly sharing their findings:

* Hamad Alghamdi
* Itay Vardi
* Mayank Rajput (https://github.com/hackelite01)
* Leonardo Souza (anauaque)
* Yuval Miller and Leon Kayaliev
* Kris Kennaway (Datadog)
* Tristan Madani (Talence Security)

There were a large number of advisories, the majority fell into some
broad categories.

## ACL, identity and permission issues

Velociraptor started off being a DFIR tool used by a small trusted
team. As the project matured, it has developed enterprise security
features:

* Multi-tenancy - being able to isolate cases into separate orgs, all
  sharing the same server.
* Multiple users and a discretional access control mechanism to
  separate and control users' actions.

Although most users still use the tool within a small trusted team it
is important to ensure that the user ACLs are properly enforced. The
recent round of security reviews tackled the Velociraptor security
model and assisted in locking down any bypasses.

The following vulnerabilities are examples where a malicious
authenticated user of the Velociraptor GUI can exceed their allowed
permissions.

* [CVE-2026-18348](./CVE-2026-18348): Velociraptor NETWORK ACL bypass via upload_azure / upload_sftp / upload_smb VQL plugins
* [CVE-2026-18635](./CVE-2026-18635): Velociraptor query plugin allows impersonation in other orgs
* [CVE-2026-18636](./CVE-2026-18636): Velociraptor VFSGetBuffer API path deny list bypass
* [CVE-2026-18638](./CVE-2026-18638): Velociraptor server crash via the SetPassword API
* [CVE-2026-18640](./CVE-2026-18640): Velociraptor directory traversal via the NewNotebook API
* [CVE-2026-18972](./CVE-2026-18972): Velociraptor authenticated identity-spoofing vulnerability
* [CVE-2026-18652](./CVE-2026-18652): Velociraptor STACK Type Download Path Bypasses Denied Prefix Check
* [CVE-2026-18860](./CVE-2026-18860): Velociraptor incorrect Org deletion permissions check
* [CVE-2026-64952](./CVE-2026-64952): Velociraptor Hunt Deletion With Insufficient Permission Check
* [CVE-2026-64954](./CVE-2026-64954): Velociraptor collect_client() Permissions Bypass


## Stability and crashes

Other vulnerabilities identify bugs in parsing edge conditions leading
to possible crashes.

* [CVE-2026-18638](./CVE-2026-18638): Velociraptor server crash via the SetPassword API
* [CVE-2026-17535](./CVE-2026-17535): Velociraptor Multiple Crashes in NTFS Parser when applied to invalid NTFS Volumes
* [CVE-2026-64951](./CVE-2026-64951): Velociraptor DoS triggered by Divide by Zero panic

## General improvements

The researchers have highlighted some design issues and helped to
harden Velociraptor

* [CVE-2026-18639](./CVE-2026-18639): Velociraptor OIDC Authenticator susceptible to email spoofing
   - Some OIDC providers allow users to spoof emails, making
     Velociraptor's reliance of emails dangerous.

* [CVE-2026-64955](./CVE-2026-64955): Velociraptor CSV Formula Injection in Export Pipeline
   - Some spreadsheet programs (e.g. MS Excel) treat CSV files as
     executable content allowing formulas to be run when loading CSV
     files.

## Upgrade

To fix these issues and others, we recommend users upgrade to the
latest [0.77.2 release](/downloads/). If you would rather not upgrade
to the latest release, you can update to the latest build from the
[previous 0.76.7 release](https://github.com/Velocidex/velociraptor/releases).


## All CVEs in v0.77

{{% children description=false grid-cols=1 %}}
