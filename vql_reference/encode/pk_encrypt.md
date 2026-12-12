# pk_encrypt



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/parsers/crypto/pubkey.go#L139" source_label="vql/parsers/crypto/pubkey.go:139" >}}

**Required permissions:** `SERVER_ADMIN`

Arg | Description | Type
----|-------------|-----
data|The data to encrypt|string (required)
signing_key|Private key to sign with|string
public_key|Public key to encrypt with. Defaults to server public key|string
scheme|Encryption scheme to use. Defaults to X509. Currently supported: X509|string
### Description

Encrypt files using pubkey encryption


