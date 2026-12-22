---
name: on-brand
description: Make or check any work so it follows an organization's brand book kept in Wesa.me. Use when writing copy, code, slides, documents or posts for a brand on Wesa.me, when someone asks what the brand says about colours, type, logo or tone, or asks whether something is on brand.
---

# Work from the brand on Wesa.me

Use the tools of the Wesa.me server. If they are missing or answer "Unauthenticated", ask the person to connect Wesa.me and sign in, then stop.

1. **Pick the organization.** Call `list_workspaces`. If the person belongs to several, ask which. Pass its slug as `organization` on every call. If it is not `open`, an admin of that organization has to open it to connected apps first; say so and stop.
2. **Read `brief` in full** before making anything. State only the facts it gives about the brand.
3. **Get the real values.** `tokens` gives colours, type and spacing as CSS, JSON or a Tailwind theme. `search_library` then `asset_file` gives the actual logo, picture or font. Never redraw a logo or guess a colour.
4. **Read the voice before writing words:** `brand_book` about "tone of voice". Write in the language the brand writes in, usually Arabic.
5. **Weigh the result.** Before handing it over, call `check` with every colour, text and ground pair, typeface and wording you used. Fix what it names and check again.

For a question about the brand, `brand_book` with the subject is enough. Answer from what it returns, and say so if the book does not cover it.

A refusal states a rule of the brand. Fix what it names; do not work around it.
