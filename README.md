# Theen plugins

Connects Claude and ChatGPT to Theen products. Each plugin holds the product's connector and a few skills that tell the assistant how to use it well.

| Plugin | What it does | Connector |
| --- | --- | --- |
| `anr` | Bio pages, short links, QR codes, socials and stats on a.nr | `https://a.nr/mcp` |
| `wesame` | Brand book, templates, library and pages on Wesa.me | `https://wesa.me/mcp` |
| `duan` | Drafts, menus, collections, languages, design and numbers of your websites on Duan | `https://duan.site/mcp` |
| `lafetah` | Screens, playlists, schedule and playback on Lafetah | `https://lafetah.com/mcp` |
| `rasiil` | Email, WhatsApp, iMessage, Telegram, push and broadcasts on Rasiil | `https://rasiil.com/mcp` |
| `yura` | Surveys and their results on Yura | `https://yura.theen.com/mcp` |
| `neocierge` | A hotel's guest bookings, requests, services and menus on Neocierge | `https://neocierge.com/mcp` |
| `baytam` | A household's tasks and invitations on Baytam | `https://baytam.com/mcp` |

You sign in with your own account in the browser. There are no keys to paste. Publishing and sending need your approval. You choose for each app where you give it: in the product (how every app starts), in the chat, or without being asked. Change it in the product, where your connected AI apps are listed. On Duan you always publish in the studio. One exception: changes to the blocks of an a.nr page that is live show straight away.

## Before you connect

| Product | What has to be allowed first |
| --- | --- |
| Wesa.me | An admin opens the organization to connected apps |
| Lafetah, Rasiil | An admin allows it for the team, under Settings, AI apps. On Lafetah you have to be an admin yourself |
| Neocierge | An owner or admin allows it for the team, under Settings, AI apps |
| Yura | An owner or admin allows it in the workspace settings, under AI apps |
| Baytam | Nothing, but only the owner of a household can share it |
| Duan | Nothing. You choose which of your sites it may use when you sign in. If you connected before version 1.1.0, connect again and allow "Prepare changes to the structure", or the tools for menus, collections, files and languages are missing |

## Claude Code

```bash
claude plugin marketplace add AccentuateValue/marketplace
claude plugin install anr@theen
claude plugin install wesame@theen
```

Install the others the same way, by the name in the table. Then run `/mcp` in a session, choose the product and sign in.

## Codex and the ChatGPT desktop app

```bash
codex plugin marketplace add AccentuateValue/marketplace
codex plugin add anr@theen
codex plugin add wesame@theen
```

Install the others the same way.

In the desktop app, restart it after adding the marketplace, then install from the Theen list in Plugins.

## Claude and ChatGPT on the web

Add the connector address from the table as a custom connector. This gives the product's tools without the skills.

- Claude: Settings, Connectors, Add custom connector.
- ChatGPT: open chatgpt.com/plugins, press plus, Add custom MCP server.

## Adding a product

It needs a public MCP server over HTTPS with OAuth sign-in and dynamic client registration, which allows callbacks to `claude.ai`, `claude.com`, `chatgpt.com` and `localhost`.

1. Copy a folder in `plugins/`, and change both manifests, `.mcp.json`, the logo and the skills.
2. Add it to `.claude-plugin/marketplace.json` (Claude) and `.agents/plugins/marketplace.json` (OpenAI).
3. Run `python3 scripts/check.py --live`.

Raise `version` in both manifests with every change, or people who installed the plugin will not get it.
