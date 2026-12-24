#!/usr/bin/env python3
"""Check that the Claude and OpenAI halves agree. With --live, also ask each server for its sign-in details."""
import json, pathlib, sys, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

root = pathlib.Path(__file__).resolve().parent.parent
errors = []


def load(path):
    return json.loads((root / path).read_text())


def need(ok, message):
    if not ok:
        errors.append(message)


def fetch(request):
    try:
        with urllib.request.urlopen(request, timeout=15) as r:
            return r.status, r.headers, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers, b""
    except OSError as e:
        return str(e), {}, b""


def live(name, url):
    """The server asks for a sign-in, and says how."""
    agent = {"User-Agent": "plugin-check"}
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list"}).encode()
    status, headers, _ = fetch(urllib.request.Request(url, body, {
        **agent, "Content-Type": "application/json", "Accept": "application/json, text/event-stream"}))
    need(status == 401 and "resource_metadata=" in (headers.get("WWW-Authenticate") or ""), f"{name}: no sign-in challenge ({status})")
    origin = "/".join(url.split("/")[:3])
    status, _, raw = fetch(urllib.request.Request(origin + "/.well-known/oauth-authorization-server", headers=agent))
    meta = json.loads(raw) if status == 200 else {}
    need("registration_endpoint" in meta and "S256" in meta.get("code_challenge_methods_supported", []), f"{name}: OAuth details incomplete ({status})")


claude = {p["name"]: p["source"] for p in load(".claude-plugin/marketplace.json")["plugins"]}
openai = {p["name"]: p["source"]["path"] for p in load(".agents/plugins/marketplace.json")["plugins"]}
folders = {p.name: f"./plugins/{p.name}" for p in (root / "plugins").iterdir() if p.is_dir()}
need(claude == openai == folders, f"plugin lists differ: claude={claude} openai={openai} folders={folders}")

servers = []
for name in folders:
    base = f"plugins/{name}"
    a, b = load(f"{base}/.claude-plugin/plugin.json"), load(f"{base}/.codex-plugin/plugin.json")
    for key in ("name", "version", "description", "homepage"):
        need(a.get(key) == b.get(key), f"{name}: {key} differs between the two manifests")
    need(a["name"] == name, f"{name}: manifest name is {a['name']}")
    for key in ("logo", "composerIcon"):
        need((root / base / b["interface"][key]).is_file(), f"{name}: {key} file is missing")
    for skill in (root / base / "skills").iterdir():
        text = (skill / "SKILL.md").read_text()
        need(f"\nname: {skill.name}\n" in text and "\ndescription: " in text, f"{name}: bad front matter in {skill.name}")
    for server in load(f"{base}/.mcp.json")["mcpServers"].values():
        need(server["type"] == "http" and server["url"].startswith("https://"), f"{name}: server must be https")
        servers.append((name, server["url"]))

if "--live" in sys.argv:
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(lambda one: live(*one), servers))

print("\n".join(errors) if errors else f"OK: {', '.join(sorted(folders))}")
sys.exit(bool(errors))
