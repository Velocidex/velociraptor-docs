---
title: parse_x509
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Parse a DER encoded x509 string into an object.

  If you have a base64 encoded certificate you will first need to strip the
  header and footer and decode it, as shown in the example below.

  ### Example

  ```vql
  SELECT parse_x509(
           data=base64decode(
             string=regex_transform(
               source=ca_certificate,
               map=dict(
                 `-+BEGIN CERTIFICATE-+`="",
                 `\n`="",
                 `-+END CERTIFICATE-+`=""),
               key="A")))[0] AS ca_cert
  FROM config
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/crypto/pkcs7.go#L64" source_label="vql/parsers/crypto/pkcs7.go:64" >}}

Arg | Description | Type
----|-------------|-----
data|X509 DER encoded string.|string (required)
### Description

Parse a DER encoded x509 string into an object.

If you have a base64 encoded certificate you will first need to strip the
header and footer and decode it, as shown in the example below.

### Example

```vql
SELECT parse_x509(
         data=base64decode(
           string=regex_transform(
             source=ca_certificate,
             map=dict(
               `-+BEGIN CERTIFICATE-+`="",
               `\n`="",
               `-+END CERTIFICATE-+`=""),
             key="A")))[0] AS ca_cert
FROM config
```


