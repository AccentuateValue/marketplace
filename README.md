# Theen plugins

Connects Claude and ChatGPT to Theen products. Each plugin holds the product's connector and a few skills that tell the assistant how to use it well.

| Plugin | What it does | Connector |
| --- | --- | --- |
| `anr` | Bio pages, short links, QR codes, socials and stats on a.nr | `https://a.nr/mcp` |
| `wesame` | Brand book, templates, library and pages on Wesa.me | `https://wesa.me/mcp` |

You sign in with your own account in the browser. There are no keys to paste. On Wesa.me, an admin has to open the organization to connected apps first.

## Claude Code

```bash
claude plugin marketplace add AccentuateValue/marketplace
claude plugin install anr@theen
claude plugin install wesame@theen
```

Then run `/mcp` in a session, choose the product and sign in.

## Codex and the ChatGPT desktop app

```bash
codex plugin marketplace add AccentuateValue/marketplace
codex plugin add anr@theen
codex plugin add wesame@theen
```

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
