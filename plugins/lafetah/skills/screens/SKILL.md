---
name: screens
description: Check a team's Lafetah screens, what they play and when, and what was really played. Use when someone asks which screens are offline or need attention, what is on a screen now or later, whether a publish has arrived, or for a playback report.
---

# Look after screens in Lafetah

Use the tools of the Lafetah server. If they are missing or answer "Unauthenticated", ask the person to connect Lafetah and sign in, then stop.

1. **Pick the team.** Call `list_workspaces`. If the person has several, ask which. Pass its slug as `team` on every call. Only a team where they are an admin and which is `open` can be used. If it is not open, an admin allows it in Lafetah, under Settings, AI apps; say so and stop.
2. **Health:** `list_screens` with `needs_attention`, then `screen_health` for each one that matters. Say what is wrong, since when, and what someone has to do at the screen. Devices cannot be restarted, reset or changed from here.
3. **What plays:** `schedule` gives what a screen normally plays, its one-off windows (in UTC) and its weekly rules (in the screen's own local time). Say times in the screen's local time.
4. **What was played:** `playback_report`, at most 90 days. It counts only playlists with proof of play switched on, so an empty report does not mean that nothing played. State the period with every figure.

A screen shows a publish only once its device has fetched it. `last_publish_reached_it` in `list_screens` says whether it has.
