---
name: bio-page
description: Build, edit, reorder, publish or review an a.nr bio page (a.nr/@name) and its blocks. Use when someone wants to change their a.nr page, add a button or link to it, start a new bio page, or learn why it gets few clicks.
---

# Work on an a.nr bio page

Use the tools of the a.nr server. If they are missing or answer "Unauthenticated", ask the person to connect a.nr and sign in, then stop.

## Change a page

1. Call `list_pages`. If there are several and the person did not say which, ask.
2. Call `get_page` and read its blocks before changing any.
3. Check whether the page is live. On a live page, `add_block`, `update_block`, `reorder_blocks` and `delete_block` show to visitors straight away. Say what you will change first, unless the person already gave the exact change.
4. Before `add_block`, call `list_block_types` with the type, so the settings use its keys.
5. To take a block off for now, use `update_block` with `is_enabled` false. Use `delete_block` only after the person confirms.

## Start a page

1. Check `list_pages` first: they may want to change a page they have. A new page counts towards their plan.
2. `create_page` makes it switched off. Fill it with `add_block`.
3. `publish_page`, to put it live. Read the answer: the person chose where they approve. With a `confirm` sentence, show them all of it here, and once they say yes to it call `approve` with the `approval` and that sentence, word for word. Without one, give them the `approve_url`, and say the page is live only once `check_approval` says approved. If the answer says it is already done, tell them what you did.

## Review a page

Read `get_page` and `page_stats` together. Suggest the few changes the numbers support, such as moving a block people click higher, and name the figure behind each. With little traffic, say there is too little to judge.

Write block text in the language the page already uses.
