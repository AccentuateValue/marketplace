---
name: links-and-qr
description: Make or change a.nr short links and QR codes, and read their click stats. Use when someone wants to shorten a URL with a.nr, get a QR code for a link, menu or page, change where a link goes, or see which links perform.
---

# a.nr short links and QR codes

Use the tools of the a.nr server. If they are missing or answer "Unauthenticated", ask the person to connect a.nr and sign in, then stop.

- **New link:** check `list_links` for one that already goes there. Then `create_short_link`; it works straight away and counts towards the plan.
- **QR code:** `create_qr_code` opens a short link or bio page the person already has, so make the link first if needed. Give them `design_url`, where they style it and download the image.
- **Something that will be printed:** point the code at a short link, since the link's destination can be changed later and the printed code stays the same.
- **Change a link:** `update_link`. The link may already be printed or shared, so be sure which one they mean. Read the answer: the person chose where they approve. With a `confirm` sentence, show them all of it here, and once they say yes to it call `approve` with the `approval` and that sentence, word for word. Without one, give them the `approve_url`, and say it changed only once `check_approval` says approved. If the answer says it is already done, tell them what you did.
- **Stats:** `account_stats` covers every link for a period; `page_stats` covers one bio page. State the period with every figure.

If a plan limit refuses a new link, pass on what a.nr said. Do not switch off or reuse another link to make room.
