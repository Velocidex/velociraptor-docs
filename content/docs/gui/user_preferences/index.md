---
title: User Preferences
menutitle: User Preferences
date: 2025-09-26
last_reviewed: 2025-09-29
draft: false
weight: 30
summary: Personalize your GUI experience
description: |
  Users can set their own preferences for several GUI aspects. These are set in the
  User Preferences panel, which is accessed by clicking the <i class="fas fa-wrench"></i>
  button next to the user name at the top-right corner of the screen.
---

Users can set their own preferences for several GUI aspects. These are set in the
User Preferences panel, which is accessed by clicking the <i class="fas fa-wrench"></i>
button next to the user name at the top-right corner of the screen.

![Adjusting user preferences](preferences_dark.svg)

- **Org selector**: The Org selector allows a user to switch to a different org.
  See the [Organizations](/docs/deployment/orgs/) section for more
  information on multi-tenancy in Velociraptor.

- **Password**: If the deployment uses `Basic` authentication mode, this allows
  the user to change their own password. See
  [Basic Authentication](/docs/deployment/security/#basic-authentication).

- **Theme**: Velociraptor offers a number of themes including several dark mode
  themes, light mode themes and some fun themes too. Find the look that fits you
  best!

- **Downloads Password**: In a number of places in the interface,
  Velociraptor offers the user the opportunity to download collected
  data. However, in many cases this data might contain malware or
  other unwanted software that typically triggers Antivirus or other
  security software. This setting allows you to define a password to
  encrypt the zip files with to avoid triggering such software.

  The download password is a **shared secret**, not a private one.
  It is not encrypted or hidden from other users: any user who can
  log in to the GUI can read it (see [Managing user preferences via
  VQL](#managing-user-preferences-via-vql) below). This lets your
  colleagues open exports you prepared for them. Choose a standard
  value that everyone on your team recognizes, such as `infected`, and
  never use a real password here.

- **Language**: Velociraptor's interface can be switched to a number of
  languages. If your favorite language is not there, consider
  [contributing a translation file](https://github.com/Velocidex/velociraptor/tree/master/gui/velociraptor/src/components/i8n)!

- **Display Timezone**: The GUI shows many timestamps throughout. Times
  are always shown in RFC-3339 / ISO-8601 which makes then unambiguous
  in all timezones. This setting switches the display to show all
  times in a particular timezone. This helps visual inspection but
  does not change the times in any way (just changes their
  representation). Internally all times are always serialized in UTC.

## Changing your own password

With Basic authentication, you can change your own password from the User
Preferences panel. Open the **Password** section, select **Update Password**,
enter the new password in both fields, and select **Submit**.

![Changing your own password](update-own-password.svg)

With any other authenticator (OIDC, OAuth2, SAML, or client certificates),
passwords are not used and the Password section is not shown. See
[Basic authentication](/docs/deployment/security/#basic-authentication) for how
Velociraptor stores and verifies passwords.

## Managing user preferences via VQL

The [user_options](/vql_reference/server/user_options/) VQL function
reads and updates the GUI preferences for a user. The `user` argument
is required whether you are reading or updating.

Any user who can log in to the GUI can read the preferences of any
other user, including their download password. No special permission
is needed. To read a user's preferences without changing anything,
call the function with only the `user` argument:

```vql
SELECT user_options(user="alice") FROM scope()
```

Updating another user's preferences requires the `SERVER_ADMIN`
permission. Users can always update their own preferences. Server
administrators typically combine `user_options` with the
[gui_users](/vql_reference/server/gui_users/) plugin to enumerate the
user accounts and then update their preferences.
