---
title: "Client Interrogation"
menutitle: "Interrogation"
date: 2024-12-29
draft: false
weight: 20
last_reviewed: 2026-12-09
description: |
  Interrogation is the term we use to describe the process of querying a host for
  its basic host information.
---

Interrogation is the term we use to describe the process of querying a host for
its basic host information.

When a new client enrolls the server automatically schedules a collection of the
`Generic.Client.Info` artifact on the client. This is a built-in artifact that
caters for all OSes but also performs some OS-specific queries on Linux and
Windows.

![initial interrogation flow](interrogation_initial.svg)

Some of the information collected by this artifact is added to the client info
database and specific fields are also indexed so that we can perform
[fast searches for clients](/docs/clients/searching/).

Interrogation happens automatically only the first time a client appears. To
refresh this information later, run the artifact yourself or schedule it with a
hunt. Any collection of the `BasicInformation` source updates the client record
as soon as the results are processed.

## Client information updates

In old versions of Velociraptor this information was not kept up to date unless
users explicitly created periodic hunts for `Generic.Client.Info`
(see [Server.Monitoring.ScheduleHunt](/artifact_references/pages/server.monitoring.schedulehunt/) for an example).
This is no longer necessary. Clients now send a small client info update to the
server automatically, so the client info database keeps itself up to date.

This background update is not a second interrogation. The client does not run
the `Generic.Client.Info` artifact again. Instead it sends a
`Server.Internal.ClientInfo` message containing a small set of fields:

- Hostname and FQDN
- Operating system and version, and architecture
- Client name, version, build time and build URL
- Labels from the client's configuration

The server merges these values into the client record and re-indexes the client
so that searches stay current. Nothing else is added. MAC addresses, the kernel
version and any data from your own sources are only collected by a real
interrogation.

### How often the update runs

The client sends this message when it starts, and then at the interval set by
`Client.client_info_update_time` in the client's config. The default is one day
(86400 seconds). A value of `-1` disables the update completely.

The message travels on the client's normal connection, so it is sent at the next
check-in after the interval expires. This is normally within one poll interval,
which is 60 seconds by default.

`Client.client_info_update_time` is a client config setting, so changing it on
the server does not change clients that are already installed. Setting it in the
`Client` section of the server config (and restarting the server) means that
every package you build from that server (MSI, DEB or RPM) includes the new
value, and clients upgraded to those packages pick it up when they restart.

If you need the latest information sooner, collect `Generic.Client.Info`
manually or with a hunt. The client record is updated as soon as the collection
finishes.

### Client version after an upgrade

The stored version is the version of the client that sent the update, taken from
the running binary. It therefore changes when the client is upgraded.

An upgrade restarts the client, and a restarted client sends its client info on
its first check-in. On a single server this means a freshly upgraded client
normally reports its new version within about one poll interval (60 seconds by
default), not after the full update period.

The update period only matters for clients that keep running while their
details change, such as a hostname change picked up by DHCP. If the periodic
update is disabled with `-1`, the stored version stays at the last reported
value until you interrogate the client again.

> [!NOTE] The interrogation report is a snapshot
> The report on the host's VQL Drilldown tab is the result of the last
> interrogation flow. It does not change when the background update runs. The
> Overview tab shows the current client record, which does reflect background
> updates.

## Custom artifact override

While the `Generic.Client.Info` artifact covers the basic information that most
people need, you may have a specific requirement to collect additional data as
part of the client interrogation flow. You cannot edit the `Generic.Client.Info`
artifact since it is a built-in artifact, however Velociraptor allows you to
override it with a customized version of the artifact. The way this works is
that if a client artifact exists with the name `Custom.Generic.Client.Info` then
interrogation flows will use that custom version instead of the built-in
artifact.

As explained in the artifact description for `Generic.Client.Info`, you can add
additional artifact sources containing your custom queries. However, the
existing sources, particularly the `BasicInformation` source, should not be
changed as the server expects fields from these sources to be present in all
interrogation flows. There are no constraints on what your custom sources can
contain.

> [!NOTE] Custom artifact override applies to interrogation only
> The background client info update described above is generated by the client
> itself and does not run any VQL. It is not affected by
> `Custom.Generic.Client.Info`, and it never returns data from your custom
> sources. Only a full interrogation collects those.
