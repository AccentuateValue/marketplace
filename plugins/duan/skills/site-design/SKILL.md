---
name: site-design
description: Make or change the design (theme) of a Duan website and show a preview. Use when someone wants their Duan site to look different, to follow a brand or the Platforms Code design system, or to fix how a page looks on a phone or in Arabic.
---

# Design a Duan site

Use the tools of the Duan server (`https://duan.site/mcp`). If they are missing, ask the person to connect Duan first.

Call `list-sites`, and give every other tool the `site` it names. If there are several and the person did not say which, ask. A design can be changed only where `may` has `themes:draft`.

1. Read all of `theme-guide` before anything else. It has the files, the template language and the rules.
2. `read-theme` shows the versions, and which one readers see. If there is already a draft, ask whether to go on with it.
3. `start-theme` makes a draft from what readers see now, from `standard`, or from `platforms-code`, the design system of Saudi government websites.
4. Read the files you will change, then `write-theme-files` with whole files and the `revision` you last saw. If it is refused because the draft changed, read it again.
5. `check-theme` until there are no mistakes.
6. `preview-theme` gives addresses that work for an hour. Passing the check does not mean that it looks right. If you can open pages, look at each one 360 and 1280 pixels wide.
7. Give the person the preview and `publish_at`. They publish it in the studio; you cannot.

**Menus, collections and languages.** What is in a menu or a collection, and which look it has, is not part of the design: skill `site-structure`. The design draws them. `theme-guide` says how, under "What a site adds to itself": the places where they may stand, and the views, which are the ways to show them. Every design has Duan's own views, and `read-theme` with the version `views` gives their files to begin from. To see changes to the structure in a draft of the design, give its version as `design` to `preview-changes`. If those changes use a view or a place of that draft, the person publishes the design first. If `preview-changes` is missing, the app was connected before Duan had it, or without allowing it: ask the person to connect Duan again and allow "Prepare changes to the structure".

Use the organization's real logo, colours and typefaces. Ask for the files if you do not have them, and never redraw a logo.
