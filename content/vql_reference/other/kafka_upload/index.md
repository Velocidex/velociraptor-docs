---
title: kafka_upload
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Upload rows to a Kafka topic.

  Rows from `query` are batched (`chunk_size`, `wait_time`) and
  produced to `topic`, or to each row's `_topic` column, as JSON
  records. `key_field` picks the column used as the record key, so
  all rows with the same key (e.g. `ClientId`) land on one partition
  in order. Brokers and credentials are best kept in a secret of type
  `Kafka Creds`.

  With `hold=TRUE` batches are never dropped: when the brokers are
  unreachable the plugin waits for them, with a periodic warning,
  while Velociraptor buffers the event queue to disk. Use it in
  monitoring artifacts.

  Emits one row per batch with `Sent`, `Failed` and `Error`.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="linux|Linux (Sumo)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/kafka/kafka.go#L48" source_label="vql/tools/kafka/kafka.go:48" >}}

**Required permissions:** `NETWORK`

Arg | Description | Type
----|-------------|-----
query|Source for rows to upload.|StoredQuery (required)
brokers|Seed brokers (host:port). Required unless a secret supplies them.|list of string
secret|Name of a 'Kafka Creds' secret supplying brokers and authentication.|string
topic|Topic to produce to. If unset each row must carry a _topic column.|string
key_field|Row column used as the record key; decides the partition (e.g. ClientId).|string
chunk_size|Rows per batch (default 1000).|int64
wait_time|Maximum seconds to buffer before flushing (default 2).|int64
timeout|Seconds to wait for a batch to be acknowledged before failing it (default 30). Ignored when hold is set.|int64
hold|Never drop records: wait for the broker indefinitely instead of failing batches after timeout. Recommended for monitoring artifacts.|bool
stall_warning|Log a warning every this many seconds while a batch waits for the broker (default 60- negative disables).|int64
compression|none/gzip/snappy/lz4 or zstd (default zstd).|string
headers|Static headers added to every record.|ordereddict.Dict
header_fields|Row columns copied into per-record headers (they stay in the payload too) e.g. Artifact/ClientId.|list of string
client_id|Kafka client id (default velociraptor).|string
use_tls|Connect to the brokers over TLS.|bool
root_ca|PEM CA certificate(s) to trust in addition to the system pool.|string
skip_verify|Disable TLS certificate verification.|bool
client_cert|PEM client certificate to present to the brokers (mutual TLS). Needs client_key and use_tls.|string
client_key|PEM private key for client_cert (unencrypted PKCS#1, PKCS#8 or EC).|string
sasl_mechanism|PLAIN, SCRAM-SHA-256 or SCRAM-SHA-512.|string
username|SASL username.|string
password|SASL password.|string
### Description

Upload rows to a Kafka topic.

Rows from `query` are batched (`chunk_size`, `wait_time`) and
produced to `topic`, or to each row's `_topic` column, as JSON
records. `key_field` picks the column used as the record key, so
all rows with the same key (e.g. `ClientId`) land on one partition
in order. Brokers and credentials are best kept in a secret of type
`Kafka Creds`.

With `hold=TRUE` batches are never dropped: when the brokers are
unreachable the plugin waits for them, with a periodic warning,
while Velociraptor buffers the event queue to disk. Use it in
monitoring artifacts.

Emits one row per batch with `Sent`, `Failed` and `Error`.


