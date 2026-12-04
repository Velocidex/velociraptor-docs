---
title: kafka_consume
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Read records from Kafka topics as rows.

  Each record becomes a row: with `decode="json"` (the default) a
  JSON object's fields become columns, otherwise the value arrives as
  text in `Value`. The record's topic, partition, offset, key,
  timestamp and headers are in `_Topic`, `_Partition`, `_Offset`,
  `_Key`, `_Time` and `_Headers`.

  With a consumer `group`, records are committed only once they have
  become rows, so a query that is stopped and restarted resumes where
  it left off. `start` decides where a new group (or a query without
  a group) begins. The query runs until cancelled, unless
  `max_records` or `idle_timeout` stops it.

  Connection settings are the same as `kafka_upload()`, and a
  `Kafka Creds` secret works for both.

build:
  list: never
---



{{< vql-meta type="Plugin" platforms="linux|Linux (Sumo)" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/tools/kafka/consume.go#L37" source_label="vql/tools/kafka/consume.go:37" >}}

**Required permissions:** `NETWORK`

Arg | Description | Type
----|-------------|-----
topics|Topics to read. Names starting with ^ are regular expressions (then all must be).|list of string (required)
group|Consumer group. Records are committed once they have become rows, so a stopped query resumes where it left off. Without a group nothing is committed and every run begins at start.|string
start|Where to begin when the group has no committed position, or with no group: latest (default) or earliest.|string
decode|json (default): a JSON object's fields become columns; raw: the value as text in a Value column.|string
max_records|Stop after this many records (default: no limit).|int64
idle_timeout|Stop after this many seconds without a new record (default: never). With a group it counts from when the group assigns partitions, which can take a few seconds.|int64
stall_warning|While no records arrive, log the client's last error at most every this many seconds (default 60, negative disables).|int64
brokers|Seed brokers (host:port). Required unless a secret supplies them.|list of string
secret|Name of a 'Kafka Creds' secret supplying brokers and authentication.|string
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

Read records from Kafka topics as rows.

Each record becomes a row: with `decode="json"` (the default) a
JSON object's fields become columns, otherwise the value arrives as
text in `Value`. The record's topic, partition, offset, key,
timestamp and headers are in `_Topic`, `_Partition`, `_Offset`,
`_Key`, `_Time` and `_Headers`.

With a consumer `group`, records are committed only once they have
become rows, so a query that is stopped and restarted resumes where
it left off. `start` decides where a new group (or a query without
a group) begins. The query runs until cancelled, unless
`max_records` or `idle_timeout` stops it.

Connection settings are the same as `kafka_upload()`, and a
`Kafka Creds` secret works for both.


