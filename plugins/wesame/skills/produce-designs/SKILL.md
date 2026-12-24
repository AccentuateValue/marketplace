---
name: produce-designs
description: Produce finished designs from an organization's published Wesa.me templates, one or many at a time. Use when someone wants a card, invitation, post or certificate made from their brand's template, or a batch of them from a list of names.
---

# Produce designs from Wesa.me templates

Use the tools of the Wesa.me server. If they are missing or answer "Unauthenticated", ask the person to connect Wesa.me and sign in, then stop.

1. `list_workspaces` for the organization (ask if there are several), then `brief`.
2. `read` with `canvas.*` lists the templates. `template` gives one in full; its `fields` are the only layers you can fill, each with its limits.
3. Match what the person gave to the fields. Ask for anything missing, such as a date or a name. Never fill a gap with placeholder text.
4. For a picture, find it with `search_library` and use its `asset_id`. Respect its expiry and permitted use.
5. **One design:** `produce`, then `render_status` until it is completed or failed. Give the library link.
6. **Many:** show the first row and the number of rows, and get a yes. Then `produce_batch` with what is common in `shared`, and `batch_status` until it finishes. Give the zip link and name any row that failed.

If a text is too long, shorten it with the person's agreement. Do not cut names.

Saving a template is a working copy; publishing one changes what the whole organization produces from. Say what will change and get a clear yes before any `publish_*` or `unpublish_*` call. Read the answer: the person chose where they approve. With a `confirm` sentence, show them all of it here, and once they say yes to it call `approve` with the `approval` and that sentence, word for word. Without one, give them the `approve_url`, and say it is done only once `check_approval` says approved. If the answer says it is already done, tell them what you did.
