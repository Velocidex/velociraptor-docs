---
title: user_options
sitemap:
  disable: true
no_edit: true
no_children: true
description: |
  Read and update the GUI options for a user.

  The `user` argument is required whether reading or updating. Call
  the function with only `user` to read the options without changing
  them.

  Any user can read any other user's options, including their
  `default_password` (the download password). The download password
  is a shared secret, not a private credential: it is used to protect
  exported zip files from antivirus quarantine, and is visible to all
  users so that colleagues can open each other's exports. Updating
  another user's options requires the `SERVER_ADMIN` permission.

  ### Example

  Read a user's options without changing them:

  ```vql
  SELECT user_options(user="alice")
  FROM scope()
  ```

  The following will set the user language to French, dark
  theme and add a sidebar link named Foobar. The default password
  for zip exports will also be set to `foobar`.

  ```vql
  SELECT user_options(user=whoami(),
         lang="fr",
         theme="veloci-dark",
         links=[dict(
            text="Foobar",
            url="https://www.google.com",
            type="sidebar",
            new_tab=TRUE), ],
          default_password="foobar")
  FROM scope()
  ```

build:
  list: never
---



{{< vql-meta type="Function" platforms="all" source_url="https://github.com/Velocidex/velociraptor/blob/master/vql/server/users/options.go#L123" source_label="vql/server/users/options.go:123" >}}

Arg | Description | Type
----|-------------|-----
user|The user whose GUI options to read or update.|string (required)
theme|Set the user's theme.|string
timezone|Set the user's timezone.|string
lang|Set the user's language.|string
org|Set the user's default org id.|string
links|Set the user's default links. This should be a list of dicts with columns: type, text, url, icon_url, new_tab, encode, parameter, method, disabled.|StoredQuery
default_password|Set the user's default password for Zip Exports. This is a shared secret, not a private credential, and can be read by other users.|string
### Description

Read and update the GUI options for a user.

The `user` argument is required whether reading or updating. Call
the function with only `user` to read the options without changing
them.

Any user can read any other user's options, including their
`default_password` (the download password). The download password
is a shared secret, not a private credential: it is used to protect
exported zip files from antivirus quarantine, and is visible to all
users so that colleagues can open each other's exports. Updating
another user's options requires the `SERVER_ADMIN` permission.

### Example

Read a user's options without changing them:

```vql
SELECT user_options(user="alice")
FROM scope()
```

The following will set the user language to French, dark
theme and add a sidebar link named Foobar. The default password
for zip exports will also be set to `foobar`.

```vql
SELECT user_options(user=whoami(),
       lang="fr",
       theme="veloci-dark",
       links=[dict(
          text="Foobar",
          url="https://www.google.com",
          type="sidebar",
          new_tab=TRUE), ],
        default_password="foobar")
FROM scope()
```


