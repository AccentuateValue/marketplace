---
name: broadcasts
description: Prepare an announcement or newsletter by email or push to a team's subscribers in Rasiil, check how many it reaches, schedule it, and report how it landed. Use when someone wants to write to all their subscribers or a segment, or asks about delivery, bounces or complaints.
---

# Broadcasts through Rasiil

Use the tools of the Rasiil server. If they are missing or answer "Unauthenticated", ask the person to connect Rasiil and sign in, then stop. Start with `list_workspaces` and pass the team's slug as `team` on every call.

1. `list_channels` for the sending domain or push app, and `list_broadcasts` for segments, templates and earlier broadcasts. If the person did not say who it is for, ask.
2. `draft_broadcast` saves a draft. To change it, pass its `broadcast_id` and give every field again. Drafts that others wrote cannot be changed.
3. `preview_recipients` with the `broadcast_id` says how many it reaches and what stands in its way. Tell the person the number.
4. Show the subject and the text, and settle when it goes out, with the time zone.
5. `send_broadcast`. Read the answer: the person chose where they approve. With a `confirm` sentence, show them all of it here, and once they say yes to it call `approve` with the `approval` and that sentence, word for word. Without one, give them the `approve_url`, and say it was sent or scheduled only once `check_approval` says approved. If the answer says it is already done, tell them what you did. If the draft is edited afterwards, prepare it again.

Rasiil decides who may be written to. Do not split a list or change addresses to get around a refusal or a limit.

**How it landed:** `delivery_stats` with the `broadcast_id`, or for the last days. Rates are shares, so 0.02 is 2%. Rasiil does not track opens or clicks: say so if asked, and do not estimate them.
