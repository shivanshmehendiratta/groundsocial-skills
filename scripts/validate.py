#!/usr/bin/env python3
"""Checks every skill: frontmatter, and that each /v1 path it uses is a live Groundsocial endpoint.

  python3 scripts/validate.py            # check only (needs network, no API key)
  python3 scripts/validate.py --write    # also rewrite each skill's "Endpoints" table from the live catalogue
"""
import json, re, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = "https://api.groundsocial.dev/v1/platforms"
PATH_RE = re.compile(r"/v1/[A-Za-z0-9_\-/{}<>@.:]+")
HEADER = "## Endpoints"


def load_endpoints():
    req = urllib.request.Request(CATALOG, headers={"user-agent": "groundsocial-skills-validate"})
    with urllib.request.urlopen(req, timeout=60) as r:
        data = json.load(r)
    out = []
    for p in data["platforms"]:
        for e in p["endpoints"]:
            rx = "^" + re.sub(r"\\\{[^}]+\\\}", "[^/]+", re.escape(e["path"])) + "$"
            out.append((e, re.compile(rx), e["path"].count("{")))
    return out


def match(path, method, endpoints):
    path = path.rstrip(".,:;`)")
    path = re.sub(r"<[^>]+>|\{[^}]+\}", "X", path)
    hits = [(e, n) for e, rx, n in endpoints if rx.match(path)]
    if not hits:
        return None
    if method:
        same = [h for h in hits if h[0]["method"] == method]
        hits = same or hits
    # prefer the most specific template (fewest path params)
    return sorted(hits, key=lambda h: h[1])[0][0]


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    fm = {}
    for line in m.group(1).splitlines():
        if re.match(r"^[a-z_]+:", line):
            k, _, v = line.partition(":")
            fm[k.strip()] = v.strip()
    return fm


def main():
    write = "--write" in sys.argv
    endpoints = load_endpoints()
    failed = False
    for skill in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name = skill.parent.name
        text = skill.read_text()
        fm = frontmatter(text)
        errs = []
        if fm.get("name") != name:
            errs.append(f"frontmatter name {fm.get('name')!r} != folder {name!r}")
        if len(fm.get("description", "")) < 40:
            errs.append("description missing or too short")
        body = text.split("\n" + HEADER)[0]
        used, seen = [], set()
        for line in body.splitlines():
            if line.lstrip().startswith("# usage:"):
                continue
            method = "POST" if "-X POST" in line else None
            for p in PATH_RE.findall(line):
                if p.startswith("/v1/utility") or p in ("/v1/platforms", "/v1/agent/signup"):
                    continue
                e = match(p, method, endpoints)
                if e is None:
                    errs.append(f"unknown endpoint {p}")
                elif e["id"] not in seen:
                    seen.add(e["id"])
                    used.append(e)
        if errs:
            failed = True
            print(f"FAIL {name}")
            for x in errs:
                print(f"     {x}")
        else:
            print(f"ok   {name} ({len(used)} endpoints)")
        if write and used:
            rows = ["| Endpoint | MCP tool | Method and path | Credits |", "|---|---|---|---|"]
            for e in used:
                cost = f"{e['credits']}" if e["credits"] else "free"
                if e["id"].startswith(("prism.", "search.", "tools.", "contentanalysis.")):
                    cost = f"up to {e['credits']} (metered)"
                rows.append(f"| `{e['id']}` | `{e['mcp_tool']}` | `{e['method']} {e['path']}` | {cost} |")
            table = (f"{HEADER}\n\nGenerated from the live catalogue ({CATALOG}) by `scripts/validate.py --write`. "
                     "Metered calls charge for the work done, usually well under the maximum.\n\n" + "\n".join(rows) + "\n")
            skill.write_text(body.rstrip("\n") + "\n\n" + table)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
