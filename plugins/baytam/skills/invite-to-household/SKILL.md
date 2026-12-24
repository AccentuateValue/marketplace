---
name: invite-to-household
description: Prepare an invitation for one person to join a household on Baytam, as family or staff. Use when a household's owner wants to add a family member, housemaid, driver, guard or another admin.
---

# Invite someone to a Baytam household

Use the tools of the Baytam server. If they are missing or answer "Unauthenticated", ask the person to connect Baytam and sign in, then stop.

1. `list_households`. If there are several, ask which one.
2. Settle the name, the role, and an email or a phone number with its country code. Use only details the person gave you.
3. **Role:** `house_member` is family; `housemaid`, `driver` and `guard` are staff. `admin` can manage the whole household: use it only if the person says so. Ask if you are not sure.
4. For staff, ask which language they read.
5. `prepare_invitation`, then give the person the `approve_url`. Nobody is invited yet; it waits 24 hours.
6. After approving, the person shares the link themselves. Baytam sends nothing. `check_prepared_invitation` says whether it was approved, not whether anyone joined.

If the tool says that this connection may not invite, the person has to connect Baytam again. Changing or removing a member is done in the Baytam app.
