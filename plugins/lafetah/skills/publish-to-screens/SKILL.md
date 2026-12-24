---
name: publish-to-screens
description: Build a playlist in Lafetah from pictures and videos, and prepare what screens play and when. Use when someone wants to put something on their screens, make or change a playlist, schedule content for certain days or hours, or take something off.
---

# Put something on Lafetah screens

Use the tools of the Lafetah server. If they are missing or answer "Unauthenticated", ask the person to connect Lafetah and sign in, then stop. Start with `list_workspaces` and pass the team's slug as `team` on every call.

1. **Files:** look in `search_media` first. `upload_asset` adds a picture or an MP4 the team has the right to show. Ask if that is not clear.
2. **Playlist:** `create_playlist_draft`, with `list_layouts` if the screen is divided. A playlist that is `in_use` cannot be changed: read it with `list_playlists`, make a new one with what should stay, and publish that.
3. **Screens:** find them with `list_screens`. If the person did not say which, ask. Passers-by see what is published.
4. **Try it:** `schedule_preview` says whether each screen would take it, and what it would play. Fix what it names.
5. **Prepare one of the two:**
   - `deploy_content` changes what the screens normally play and keeps their schedule.
   - `publish_schedule` replaces everything: the normal playlist, every window and every weekly rule. Read `schedule` first and send back all that should stay.
6. Say which screens change. Read the answer: the person chose where they approve. With a `confirm` sentence, show them all of it here, and once they say yes to it call `approve` with the `approval` and that sentence, word for word. Without one, give them the `approve_url`, and say it is published only once `check_approval` says approved. If the answer says it is already done, tell them what you did. `changed_since` means that something was edited in between: prepare it again.

One-off windows take a date and time with a UTC offset. Weekly rules take the screen's local time, and day 1 is Monday.
