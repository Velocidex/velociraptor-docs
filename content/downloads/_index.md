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
release: 0.77.5
base_release: 0.77.5
arches:
  - desc: Windows AMD64 (64-bit) Executable
    name: windows-amd64.exe.gz
    hash: b76d12a9a7302b8942944f3e51f3ab74d0b5f8e73bff6497c60644f24f2eda6f
    platform: windows

  - desc: Windows AMD64 (64-bit) MSI
    name: windows-amd64.msi
    hash: e59fbd100406d9dcc1568532b6584c6281a2855cbe0bd0b3fe03ce8228b9d833
    platform: windows

  - desc: Windows ARM64 Executable
    name: windows-arm64.exe.gz
    hash: c36bca6415e8f0676a63dbca23fb01fccdf2d825c8b2aaede7fcf4eff646dd3d
    platform: windows

  - desc: Windows ARM64 MSI
    name: windows-arm64.msi
    hash: ad6f9df4af36e4dbaade06b70a3c808d84af871f93188951fe48e9feb58b624c
    platform: windows

  - desc: Linux Ubuntu 26.04 AMD64 and later. Recommended for servers.
    name: linux-amd64.gz
    hash: 3d0edab15b31bfb89f8354d0452e3732cbc1df004adc1bc975f2c9acbdc5396e
    platform: linux

  - desc: Linux Ubuntu 26.04 ARM and later. Recommended for servers or containers.
    name: linux-arm64.gz
    hash: 0f0f355b5bafe66b6ffa8de6d02810d086303ad1a3c4919c15dc19e45079c4d7
    platform: linux

  - desc: Linux Static Build (Older Releases, e.g. RHEL, Centos) Recommended for clients.
    name: linux-amd64-musl.gz
    hash: aee2c5f2a5199ef96bd6180b1319abf7522772ea3b224588bcf934c84728db54
    platform: linux

  - desc: Linux Sumo build. Recommended for servers.
    name: linux-amd64-sumo-musl.gz
    hash: fccf519c12d4556d3e49b7576928318f3bb358ca91d7d8664929919c20a1b498
    platform: linux

  - desc: MacOS AMD64
    name: darwin-amd64.gz
    hash: 948545aee76f664652cb96bc937d3d155d34ebf93ef1e235ada73ddeba553c27
    platform: apple

  - desc: MacOS ARM (M1, M2 chipsets)
    name: darwin-arm64.gz
    hash: 4af3c35db4305e7523003b2889db8adf6aeddccdfc7ccc8ed6778b88a0e32004
    platform: apple

  - desc: FreeBSD AMD64
    name: freebsd-amd64
    hash: 512cd253b2f3e3136a897fc080c9f04de4b6d577fce370126ef4a2520c697c2c
    platform: freebsd
    release: 0.77.1
    base_release: 0.77.1

  - desc: Windows AMD64 (64 bits) Executable For Windows 7 Only
    name: windows-amd64-legacy.exe.gz
    hash: 4385043c3811f6c0fe4ec7e375e434d92510e75f57950fba4dfb684b1547a353
    platform: windows
    release: 0.77.5
    base_release: 0.77.5

  - desc: Windows 32 bits Executable For Windows 7 Only
    name: windows-386-legacy.exe.gz
    hash: e1b41f18c26bff2a726bff0ee2eab3a1534415f435987409e7457d18a7d65fff
    platform: windows
    release: 0.77.5
    base_release: 0.77.5

description: |
  Velociraptor is open source software and is free for anyone to use under the
  [AGPL License](https://github.com/Velocidex/velociraptor?tab=License-1-ov-file#readme).
---

Velociraptor is open source software and is free for anyone to use under the
[AGPL License](https://github.com/Velocidex/velociraptor?tab=License-1-ov-file#readme).

This page is for the current release. [The previous Release is 0.77.4](/downloads/previous_downloads/).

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

> [!NOTE] Support for Windows 7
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
