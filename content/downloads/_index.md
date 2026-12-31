---
type: wide
cascade:
  type: wide
sidebar:
  exclude: true
title: "Downloads"
date: 2021-06-23T08:29:57Z
draft: false
weight: 25
no_children: true
release: 0.77.6
base_release: 0.77.6
arches:
  - desc: Windows AMD64 (64-bit) Executable
    name: windows-amd64.exe.gz
    hash: 7b7e345f920fdb5cce6929f65be94e581d292d6f9d834d9c65b9cacbad732863
    platform: windows

  - desc: Windows AMD64 (64-bit) MSI
    name: windows-amd64.msi
    hash: 7487b94a488d4a193e170de19f7cba3a12ade3255319eb5c187abf0a04166e75
    platform: windows

  - desc: Windows ARM64 Executable
    name: windows-arm64.exe.gz
    hash: 1d625d8c9abf0785caf790a94e17c39515601c1561b8a62940a41b3f06b0b476
    platform: windows

  - desc: Windows ARM64 MSI
    name: windows-arm64.msi
    hash: 9b6795f4cd15175259f02d22d4ea68dcfc17fe0ae7b211b57040fd19337a699e
    platform: windows

  - desc: Linux Ubuntu 26.04 AMD64 and later. Recommended for servers.
    name: linux-amd64.gz
    hash: da1fe7d93def55dbf390f09667abbab94c47f1070bdc6e65199518166271e314
    platform: linux

  - desc: Linux Ubuntu 26.04 ARM and later. Recommended for servers or containers.
    name: linux-arm64.gz
    hash: e428d95738429023b0d43045ef8700a13127f9d3f95abfae26fbc816746e6348
    platform: linux

  - desc: Linux Static Build (Older Releases, e.g. RHEL, Centos) Recommended for clients.
    name: linux-amd64-musl.gz
    hash: ebe1cb211a04037bd232c1f6e4931b5b57caf55506c653e4c8d2a515e062b29d
    platform: linux

  - desc: Linux Sumo build. Recommended for servers.
    name: linux-amd64-sumo-musl.gz
    hash: 4716759b64724a078e1f58ca5017deab8f44c4ad5d3d00f04ef39247dafb30f4
    platform: linux

  - desc: MacOS AMD64
    name: darwin-amd64.gz
    hash: e4e3bec9b91f717847155ef06371b6d08d681b0a095f623af5c5731ed85cc8f3
    platform: apple

  - desc: MacOS ARM (M1, M2 chipsets)
    name: darwin-arm64.gz
    hash: a9cf975c825df11881392b05ccf0795d3d56a8185a341dc4e674d121281f7199
    platform: apple

  - desc: FreeBSD AMD64
    name: freebsd-amd64
    hash: 512cd253b2f3e3136a897fc080c9f04de4b6d577fce370126ef4a2520c697c2c
    platform: freebsd
    release: 0.77.1
    base_release: 0.77.1

  - desc: Windows AMD64 (64 bits) Executable For Windows 7 Only
    name: windows-amd64-legacy.exe.gz
    hash: fd4ec151d0b53228cf6bb96dedcb044b267bf08591b54d12b67f692f239bcec8
    platform: windows
    release: 0.77.6
    base_release: 0.77.6

  - desc: Windows 32 bits Executable For Windows 7 Only
    name: windows-386-legacy.exe.gz
    hash: e9ff69118b8ba9f076232f256231add2484b704eba187cfcbb21ec0d1460adfc
    platform: windows
    release: 0.77.6
    base_release: 0.77.6

description: |
  Velociraptor is open source software and is free for anyone to use under the
  [AGPL License](https://github.com/Velocidex/velociraptor?tab=License-1-ov-file#readme).
---

Velociraptor is open source software and is free for anyone to use under the
[AGPL License](https://github.com/Velocidex/velociraptor?tab=License-1-ov-file#readme).

This page is for the current release. Previous releases can be found on the
[Releases page at GitHub](https://github.com/Velocidex/velociraptor/releases).

{{< release_download >}}

## Release notes

* Full release notes are published in our [release blog post](/blog/2026/2026-05-31-release-notes-0.77/)

* From this release we no longer publish 32 bit Windows
  binaries. Instead we added ARM64 Windows binaries and MSI. If you
  need 32 bit binaries you can build from source using `make
  windowsx86` at the top level of the repository.

## The Sumo build

In recent releases, the build was split into two:

1. The regular build is suitable for both clients and servers. It
   reduces binary size by removing some large dependencies.
2. The Sumo build includes additional dependencies which inflate the
   size of the binary.

In particular, the Sumo build uses the official AWS SDK, while the
regular build uses the light weight Minio client library. If your
server needs AWS integration (particularly around credentials) you
will probably need to use the Sumo build.

> [!WARNING] Support for Windows 7
> Golang has officially [ended support for Windows
> 7](https://github.com/golang/go/issues/57003) with the Go 1.20
> release. Current builds do not support this platform.
>
> The Windows 7 binaries mentioned above are built with the deprecated
> Go 1.20 release which is known to work on Windows 7.
>
> However, note the following caveats:
>
> * To build under this unsupported Go version we had to freeze
>   dependencies. Therefore this build includes known buggy and
>   unsupported dependencies.
>
> * This build may be insecure! since it includes unsupported
>   dependencies.
>
> * We might disable some feature (VQL plugins) that can not be easily
>   updated. These builds may miss some specific functionality.
>
> * If you need to use these builds for an offline collector we
>   recommend using [the generic collector](/docs/deployment/offline_collections/#the-generic-collector).
>
>
> **Do not use this build in a general deployment!** Only use it for
> deploying on deprecated, unsupported operating systems:
>
> * Windows 7
> * Windows 8, 8.1


## Verifying your download

The Velociraptor releases are signed using gpg with key ID
`0572F28B4EF19A043F4CBBE0B22A7FB19CB6CFA1`.

You can verify the signature using `gpg`:

```sh
$ gpg --verify velociraptor-v0.73.3-linux-amd64.sig
gpg: assuming signed data in 'velociraptor-v0.73.3-linux-amd64'
gpg: Signature made Mon 04 Nov 2024 07:36:05 SAST
gpg:                using RSA key 0572F28B4EF19A043F4CBBE0B22A7FB19CB6CFA1
gpg: Good signature from "Velociraptor Team (Velociraptor - Dig deeper!  https://docs.velociraptor.app/) <support@velocidex.com>" [unknown]
gpg: WARNING: This key is not certified with a trusted signature!
gpg:          There is no indication that the signature belongs to the owner.
Primary key fingerprint: 0572 F28B 4EF1 9A04 3F4C  BBE0 B22A 7FB1 9CB6 CFA1

```

You can import the key from your favorite key server:

```sh
$ gpg --search-keys 0572F28B4EF19A043F4CBBE0B22A7FB19CB6CFA1
gpg: data source: https://keys.openpgp.org:443
(1)     Velociraptor Team (Velociraptor - Dig deeper!  https
          3072 bit RSA key B22A7FB19CB6CFA1, created: 2021-10-29
Keys 1-1 of 1 for "0572F28B4EF19A043F4CBBE0B22A7FB19CB6CFA1".  Enter number(s), N)ext, or Q)uit >
```
