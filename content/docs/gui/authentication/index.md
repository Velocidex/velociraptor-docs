---
menutitle: Authenticating Users
title: Authenticating Users
date: 2025-01-29
draft: true
weight: 10
summary: |
  How Velociraptor matches account records to identities from
  Basic and external authentication providers, and when stored
  passwords are used.
description: |
  Velociraptor matches account records by name to identities from
  Basic or external authentication providers such as OIDC, OAuth2,
  SAML, or client certificates, and ignores stored passwords when
  an external provider is used.
---

https://github.com/Velocidex/velociraptor/tree/master/api/authenticators

Under Basic authentication the account record holds a password. Under an
external provider (OIDC, OAuth2, SAML, or client certificates) the record is
matched to the provider's identity at login instead, and the password is not
used.

The account match is by name. Velociraptor reads a username from the identity
provider's claims and looks for an account with that exact name. The claim
defaults to the user's email address and can be changed with
`GUI.authenticator.claims.username`. If no account matches, the login is
refused, because Velociraptor does not create accounts on the fly unless you
have configured claim-based role mapping. Create the accounts first, using
usernames that match what your provider sends. See
[Authentication Providers](/docs/deployment/server/key_concepts/#authentication-providers)
and
[Configure SSO Authentication](/docs/deployment/server/deployment_example/#configure-sso-authentication).

For OIDC, Velociraptor also pins the identity on first login. It stores the
provider's `oid` (or `sub`) claim on the account, and a later login that
arrives with a different value is rejected. This stops a recycled email
address from taking over an existing account. The pin does not appear in the
GUI; the `user_create()` function can set it up front with `sub=`.

Passwords are only meaningful under Basic authentication. With an external
provider the storage is ignored: the GUI hides the password controls, and any
hash that exists (including the random one written for a `GUI.initial_users`
entry) is never checked. Setting a password through the API does not change
this; it writes a hash that no authenticator will consult.

A common authentication setup process is:

- start on Basic authentication with `GUI.initial_users` to bootstrap an
  administrator
- create the rest of the accounts that will use SSO (without setting
  passwords)
- switch `GUI.authenticator.type` to the SSO provider and restart

After that switch the stored passwords stop mattering and identities are
matched by claim.
