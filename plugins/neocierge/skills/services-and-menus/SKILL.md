---
name: services-and-menus
description: Write or change what a hotel offers its guests in Neocierge, such as services, prices and restaurant menus. Use when hotel staff want to add a service, change a price, show or hide a service, or update a venue's menu or its translations.
---

# Services and menus in Neocierge

Use the tools of the Neocierge server. If they are missing or answer "Unauthenticated", ask the person to connect Neocierge and sign in, then stop. Start with `list_properties` and pass the hotel's slug as `property` on every call. Changing services and menus needs the manager role or above.

Never make up a price, opening hours or an ingredient. Ask.

## Services

1. `service_catalog` shows what is there, the categories, and services that guests do not see.
2. `draft_service` saves a new one that guests do not see. Give it hours or a venue, or guests find no times. Do not ask guests for payment details, passwords or identity documents.
3. `change_service` prepares a new price, or showing or hiding a service. Bookings already made keep their price.

## Menus

1. `get_menu` without an id lists the venues; with `facility_id` it gives the whole menu.
2. `propose_menu` replaces the menu whole. Send back everything that should stay, with prices and translations, and change only what was asked.
3. Tell the person what is added, changed and taken off.

Guests read in many languages. Write in one and give the others under `translations`, Arabic first.

Read the answer: the person chose where they approve. With a `confirm` sentence, show them all of it here, and once they say yes to it call `approve` with the `approval` and that sentence, word for word. Without one, give them the `approve_url`, and say guests see it only once `check_approval` says approved. If the answer says it is already done, tell them what you did.
