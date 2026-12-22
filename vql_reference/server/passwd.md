# passwd



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/password.go#L68" source_label="vql/server/users/password.go:68" >}}

Arg | Description | Type
----|-------------|-----
user|The user to set password for. If not set, changes the current user's password.|string
password|The new password to set.|string (required)
### Description

Updates the user's password.


