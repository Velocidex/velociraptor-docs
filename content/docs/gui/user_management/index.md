---
title: Managing Users
menutitle: Managing Users
date: 2026-03-10
last_reviewed: 2026-12-30
draft: false
weight: 20
summary: Learn how to manage users in the GUI
description: Learn how to manage users in the GUI
---

The **Users** screen is where administrators configure who can use Velociraptor
and what each user is allowed to do. Users are either people who sign in to the
GUI, or dedicated API accounts used for automation which connect and
authenticate with client certificates.

![Users screen](users-list.png)

Before you add user accounts, it helps to understand how Velociraptor models
user access:
- A user account is _global_ to the server, but its
  [role and access permissions](/docs/deployment/security/#roles-and-permissions)
  are assigned separately in each [organization](/docs/deployment/orgs/).
- The same user account can be an administrator in one org and a read-only
  (non-administrator) in another, and have no access at all in a third org.
  Access comes only from the roles and permissions assigned within that org, so
  a user with none assigned in an org cannot use it and, unless they are an
  Organization Administrator in the root org, will not see it in the org
  switcher.

> [!NOTE] This page only covers managing users via the GUI
> Users can also be created and administered outside the GUI: with the `user`
> and `acl` CLI commands, or at runtime with the VQL functions such as
> `user_create()`, `user_grant()`, `user_delete()`, and `user_options()`.
>
> Changes made in the GUI or through VQL take effect immediately. Changes made
> with the `user` and `acl` CLI commands only take effect after a server
> restart. See the [`user`](/docs/cli/commands/user/) and
> [`acl`](/docs/cli/commands/acl/) commands, and the
> [VQL reference](/vql_reference/server/) for the user functions.

## Opening the Users screen

Select **Users** in the sidebar. The screen only appears for administrators of
the current org: users who have `server_admin` in that org, or `org_admin`
while in the root org. Because `org_admin` only exists in the root org, an
Organization Administrator sees the screen only while in the root org. In a
child org the screen appears only for a user with `server_admin` there, even
if they are also an Organization Administrator in the root org. If you do not
see **Users** in your sidebar, check that you are in the org where you hold one
of those permissions.

The two roles differ in scope, and the names can be confusing. The Server
Administrator role is per org: assigning it in one org gives a user
`server_admin` in that org only, not across the whole server. It is not a global
root account. The Organization Administrator permission is the global one, but
it only exists in the root org: the GUI grays the role out in child orgs, and
assigning it there has no effect. Assigning the Server Administrator role in the
root org grants both, because the role also includes `org_admin` in the root
org. See
[Choosing a role](/docs/deployment/security/#choosing-a-role)
for more information.

![Accessing the Users screen](users-page.svg)

## Add a user

Start by creating the account. Select the **Add user**
(<i class="fa-solid fa-plus"></i>) button, enter a username, and select
**Do it!**.

![Add a new user dialog](add-user-dialog.svg)

The account is created in the current org with the **Read-Only User** role. That
is a deliberately cautious default: it lets the user sign in and look at
results, but not collect new data or change anything.

That default matters more than it looks. Velociraptor refuses a GUI login unless
the account can at least read results (`READ_RESULTS`), so an account with no
roles cannot sign in. The GUI defaults to granting Read-Only User automatically,
but users created through the API or CLI with an empty role list stay locked out
until you explicitly grant them roles. See
[Roles and permissions](/docs/deployment/security/#roles-and-permissions)
for the full scopes of every role.

## Assign a user to organizations

A user can belong to more than one org, and have different levels of access in
each. Because roles and extra permissions are scoped to an org, the same user,
for example, can be an administrator in one org and read-only in another.

![Assign a new user to orgs](roles-permissions.svg)

Select the user in the list, choose **Assign user to Orgs**, pick one or more
orgs, and select **Do it!**.

![Org selection dialog](assign-user-to-orgs.png)

> [!NOTE] The org switcher and org access
> An org can appear in the switcher even when you cannot switch into it. A root
> Organization Administrator sees every org in the switcher so that they can
> assign users into them, but switching into an org still requires at least
> Read-Only User access there. This is also why creating an org from a notebook
> with `org_create()` does not give you access to it: the function creates the
> org but does not add you as a member. The built-in `Server.Orgs.NewOrg`
> artifact does add the creator as its administrator, which is why it is a more
> convenient way to create an org.

## Change roles and permissions

Select a user, then choose the org where you want to change their access. Under
**Roles**, turn roles on or off for that org. The **Effective Permissions**
panel shows the combined result, so you can see exactly what the user ends up
with.

![Roles, Extra Permissions, and Effective Permissions panel](roles-permissions2.svg)

The **Effective Permissions** panel lists every permission with its current
state. A permission that a selected role grants, or that you have already
added as an extra permission, shows up checked and disabled, so there is
nothing to toggle there. A permission that is not granted shows up unchecked;
toggle it on to grant it as an extra permission. The **Extra Permissions**
card only appears once the user has at least one permission that their roles do
not provide, and lists those permissions checked. Toggle one off there to
remove it; toggling the last one off hides the **Extra Permissions** card
again. An account that already has everything, such as a Server Administrator,
therefore has no **Extra Permissions** card, because there is nothing left to
add.

Roles themselves are additive: a user can hold several at once, and the
effective permissions are the union of everything granted. That is also why you
cannot take a single permission _away_ from a role. To narrow someone's access,
remove the role, then toggle back on only the permissions they still need in
**Effective Permissions**.

Changes made here take effect immediately, with no server restart needed.
Changes made with the `acl` CLI command are different: those do need a restart.

> [!TIP] Velociraptor does not support custom roles
> Velociraptor has a fixed set of built-in roles that support common
> investigative use cases, and does not provide a way to define your own.
>
> To give an account a combination of permissions that no single role covers,
> choose the closest role whose permissions are all wanted, assign it, and
> toggle the rest on in **Effective Permissions**. If a role includes a
> permission the account should not have, leave the role off and grant only
> the individual permissions needed. The result is stored per user and per
> org, so repeat the same choices for each account. If none of the built-in
> roles comes close to what you need, then raise this with us on the
> [Velociraptor issue tracker](https://github.com/Velocidex/velociraptor/issues).

## User accounts, SSO, and passwords

An account is a record on the Velociraptor server. Whether it has a password
depends on how the server authenticates users:

- **Basic authentication**: the account stores a password. Administrators can
  [reset another user's password](#reset-another-users-password), and users
  can change their own from
  [User Preferences](/docs/gui/user_preferences/#changing-your-own-password).
- **External authentication** (OIDC, OAuth2, SAML, or client certificates):
  passwords are not used. The identity provider or client certificate
  authenticates the user, and Velociraptor matches the signed-in name to an
  account with that exact name. Create the account on the Users screen first,
  with a username matching what the provider sends. The password controls and
  **Update User Password** option are hidden. See
  [Authentication Providers](/docs/deployment/server/key_concepts/#authentication-providers)
  and
  [Configure SSO Authentication](/docs/deployment/server/deployment_example/#configure-sso-authentication).

Roles, org memberships, and extra permissions are managed the same way either
way.

## Reset another user's password

When using the Basic authentication scheme, users can change their own password
from the
[User Preferences](/docs/gui/user_preferences/#changing-your-own-password)
screen. Only administrators can reset another user's password.

If the server uses Basic authentication, an administrator can reset another
user's password on the **Users** screen. Select the user, choose **Update User
Password**, then enter and confirm the new password.

![Update User Password dialog](update-user-password.png)

If the server uses external authentication, this option is hidden. The password
lives in your identity provider, and the stored one is ignored. See
[User accounts, SSO, and passwords](#user-accounts-sso-and-passwords).

> [!WARNING] Basic authentication and org separation
> With Basic authentication, a Server Administrator in any org, or an
> Organization Administrator in the root org, can reset any user's password.
> This is an unavoidable design consequence of allowing a Server Administrator
> to add accounts to their org: a Server Administrator in a child org can add
> an account from another org to their own org and then reset its password. Do
> not use Basic authentication where non-root org administrators are
> untrusted. See
> [Basic authentication](/docs/deployment/security/#basic-authentication).

## Remove or delete a user

In Velociraptor, a user is a per-org membership, so removing one is also
a per-org operation. That is the source of a lot of confusion, because the
screen has no "delete" button and there are two different things you might be
trying to do.

To remove a user from a single org, turn off all of their roles in that org.
If the user has any extra permissions there, toggle those off under **Extra
Permissions** as well. Once the user has no roles and no extra permissions in
the org, they are removed from it. If turning off the last role is what empties
the account, the GUI asks you to confirm ("You are about to remove user X from
Org Y") first. This is the only removal path in the GUI, and it only affects
the org you are working in. The account itself still exists, and any membership
it has in other orgs is untouched.

![Confirmation dialog when removing a user from an org](remove-user-confirm.png)

To delete an account server-wide, use
[`user_delete()`](/vql_reference/server/user_delete/)
in a notebook. It takes the user name, `really_do_it=TRUE`, and an `orgs` list
as args. To remove the account everywhere, pass every org from `orgs()`:

```vql
SELECT * FROM foreach(
  row={ SELECT * FROM orgs() },
  query={
    SELECT user_delete(user="TestUser", really_do_it=TRUE, orgs=OrgId)
    FROM scope()
  })
```

Deleting the account is the safer choice when someone has permanently left your
organization. Removing them from an org leaves the account itself in place: it
may still have access to other orgs, and someone could grant that idle account
permissions later without realizing it was supposed to be gone.

To find dormant accounts, run
[`gui_users()`](/vql_reference/server/gui_users/)
in a notebook: each row's `stats` column includes `last_active_time` and
`last_ip_address`, so an account nobody has used in months is a good candidate
for removal. Alternatively, for a single account, you can hover over the
activity indicator for a specific user to see this information, as described in
the next section.

## Activity status

The indicator beside each name shows how recently that account was active.
Velociraptor records a `last_active_time` on every authenticated request, and
the Users screen turns it into one of three states:

- A green dot means the user was active within the last 15 minutes.
- A pulsing warning triangle means they were active within the last 24 hours,
  but not in the last 15 minutes.
- A solid warning triangle means they have not been seen for more than 24 hours,
  or have never signed in.

Hover over the indicator to see how long ago the user was last active and the IP
address they last connected from. Any authenticated request counts as activity,
not just signing in, so a user with an open session or a running query stays
marked as online.

![Users in each activity state](activity-status.png)

## Audit log

Sign-in activity is recorded in the server's audit log, the `Server.Audit.Logs`
event-monitoring artifact. To read it, open **Server Events**, select
`Server.Audit.Logs`, and use the **Logs** table; entries are grouped by day.
Each row shows the server time, the operation, the principal, and a `details`
object with the remote address and the authenticator.

![Server audit log showing a Login event](audit-log.png)

An OIDC login records a `Login` operation against the matched account name. A
failed Basic login is recorded as `Invalid password`, or as
`User rejected by GUI` when the account is not permitted to sign in. A
successful Basic login does not add an audit entry: it appears only in the
server's HTTP access log.

See
[Audit logging](/docs/deployment/logging/#audit-logging)
for what the audit component captures and how audit events are forwarded.

## API users

API users sit in the same **Users** list as everyone else; they are ordinary
accounts that call the gRPC API. The difference is how they authenticate to
that API: the gRPC endpoint requires a client certificate issued by the
Velociraptor CA on every connection, so a password or SSO login does not work
there. Granting the **API Client** role to an existing account does not change
how it signs in to the GUI or issue it a certificate; the role only adds the
permissions it carries. An API user needs the **API Client** role in addition
to whatever role grants the actions it performs. For API-specific setup, see
[Managing API roles](/docs/server_automation/server_api/#managing-api-roles).
