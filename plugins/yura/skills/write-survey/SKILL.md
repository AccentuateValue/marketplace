---
name: write-survey
description: Write, change, translate or publish a survey in Yura. Use when someone wants a new survey, form or questionnaire, wants to change or translate a draft, add logic to it, or put it live.
---

# Write a survey in Yura

Use the tools of the Yura server. If they are missing or answer "Unauthenticated", ask the person to connect Yura and sign in, then stop. If only reading tools are there, the person did not allow drafts: they connect again and allow it.

1. `list_surveys` gives the workspaces and surveys. If several workspaces can take drafts, ask which. If there is none, an owner or admin allows AI apps in the workspace settings; say so and stop.
2. Settle what the person wants to learn and who answers. `list_templates` may have a good start.
3. `create_survey_draft` in the language of the people who answer. Then `add_questions`:
   - about ten questions or fewer, easy ones first
   - real words for every choice, and few required questions
   - a title and a sentence on the welcome screen with `update_welcome`, or turn it off.
4. Add logic last, with the ids you got back: `set_show_if` and `set_jump_rules`.
5. `read_survey` again, settle what is "Still needed", and check any logic with `try_survey`.
6. **Other languages:** `add_language`, `read_translations`, then `set_translations`.
7. `ask_to_publish`. Read the answer: the person chose where they approve. With a `confirm` sentence, show them all of it here, and once they say yes to it call `approve_publish_request` with the `requestId` and that sentence, word for word. Without one, give them the `approveUrl`, and say it is live only once `check_publish_request` says approved. If the answer says it is already done, tell them what you did. What waits, waits 24 hours. If the draft changes, ask again.

Only drafts written by the person's own AI apps can be changed here. Surveys written in Yura can be read, not changed. For one of those, offer to write a new draft.
