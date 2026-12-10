#!/usr/bin/env python3
"""Development-log panel for the profile README.

Queries the GitHub GraphQL API for the profile owner's *public* activity and renders
two SVG panels (light + dark) in the Engineering Journal style. Every number on the
panel comes straight from the API response; nothing is estimated or hard-coded.

Usage:
  GH_TOKEN=... python3 scripts/devlog.py <login> <out_dir>
  python3 scripts/devlog.py <login> <out_dir> --mock sample.json   # offline render test
"""
import datetime as dt
import json
import os
import sys
import urllib.request
from xml.sax.saxutils import escape

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { totalContributions }
      totalCommitContributions
      totalPullRequestContributions
    }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""

PALETTES = {
    "light": dict(page="#F5F4EF", ink="#171918", muted="#858780", rule="#D6D5CC",
                  lime="#C6F36B", on_lime="#171918", bar=["#C6F36B", "#171918", "#5E605A", "#9A9C95", "#C9C9C1", "#E2E1D9"]),
    "dark": dict(page="#111311", ink="#F5F4EF", muted="#858780", rule="#2B2E2A",
                 lime="#C6F36B", on_lime="#111311", bar=["#C6F36B", "#F5F4EF", "#A9ABA4", "#6F716B", "#474A45", "#2F322E"]),
}
SANS = "Archivo, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'IBM Plex Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json",
                 "User-Agent": "devlog-panel"})
    with urllib.request.urlopen(req, timeout=30) as r:
        payload = json.load(r)
    if payload.get("errors") or not payload.get("data", {}).get("user"):
        raise SystemExit(f"GraphQL error: {payload.get('errors')}")
    return payload["data"]["user"]


def summarise(user):
    cc = user["contributionsCollection"]
    totals = {}
    for repo in user["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            totals[e["node"]["name"]] = totals.get(e["node"]["name"], 0) + e["size"]
    grand = sum(totals.values()) or 1
    ranked = sorted(totals.items(), key=lambda kv: -kv[1])
    top = [(n, s / grand) for n, s in ranked[:5]]
    rest = 1 - sum(p for _, p in top)
    if rest > 0.005:
        top.append(("Other", rest))
    return {
        "contributions": cc["contributionCalendar"]["totalContributions"],
        "commits": cc["totalCommitContributions"],
        "prs": cc["totalPullRequestContributions"],
        "repos": user["repositories"]["totalCount"],
        "languages": top,
    }


def panel(s, mode, generated):
    c = PALETTES[mode]
    W, H, M = 1200, 330, 48
    t = lambda x, y, txt, size, fill, fam=MONO, weight=400, anchor="start", ls=0: (
        f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" font-weight="{weight}" '
        f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}">{escape(str(txt))}</text>')
    b = [f'<rect width="{W}" height="{H}" fill="{c["page"]}"/>',
         t(M, 42, "LOG / PUBLIC ACTIVITY — LAST 12 MONTHS", 12, c["ink"], weight=600, ls=1.2),
         t(W - M, 42, f"GENERATED {generated} · GITHUB GRAPHQL API", 12, c["muted"], anchor="end", ls=1),
         f'<line x1="{M}" y1="60" x2="{W - M}" y2="60" stroke="{c["rule"]}"/>']
    cells = [("CONTRIBUTIONS", s["contributions"]), ("COMMITS", s["commits"]),
             ("PULL REQUESTS", s["prs"]), ("PUBLIC REPOSITORIES", s["repos"])]
    cw = (W - 2 * M) / len(cells)
    for i, (label, val) in enumerate(cells):
        x = M + i * cw
        if i:
            b.append(f'<line x1="{x - 16}" y1="80" x2="{x - 16}" y2="168" stroke="{c["rule"]}"/>')
        b.append(t(x, 98, label, 11, c["muted"], ls=1.3))
        b.append(t(x, 160, f"{val:,}", 56, c["ink"], fam=SANS, weight=800, ls=-1))
    b.append(f'<line x1="{M}" y1="190" x2="{W - M}" y2="190" stroke="{c["rule"]}"/>')
    b.append(t(M, 220, "LANGUAGES BY CODE SIZE — PUBLIC, NON-FORK REPOSITORIES", 11, c["muted"], ls=1.3))
    x, bw = M, W - 2 * M
    for i, (name, pct) in enumerate(s["languages"]):
        w = bw * pct
        b.append(f'<rect x="{x:.1f}" y="236" width="{max(w - 2, 1):.1f}" height="14" fill="{c["bar"][min(i, 5)]}"/>')
        x += w
    lx = M
    for i, (name, pct) in enumerate(s["languages"]):
        b.append(f'<rect x="{lx}" y="276" width="10" height="10" fill="{c["bar"][min(i, 5)]}" '
                 f'stroke="{c["rule"]}"/>')
        label = f"{name} {pct * 100:.1f}%"
        b.append(t(lx + 18, 286, label, 13, c["ink"]))
        lx += 18 + len(label) * 8.2 + 30
    alt = (f"Public GitHub activity, last 12 months: {s['contributions']} contributions, {s['commits']} commits, "
           f"{s['prs']} pull requests, {s['repos']} public repositories. Languages: "
           + ", ".join(f"{n} {p * 100:.1f}%" for n, p in s["languages"]) + f". Generated {generated}.")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'role="img" aria-label="{escape(alt, {chr(34): "&quot;"})}"><title>{escape(alt)}</title>{"".join(b)}</svg>')


def main():
    login, out = sys.argv[1], sys.argv[2]
    if "--mock" in sys.argv:
        user = json.load(open(sys.argv[sys.argv.index("--mock") + 1]))
    else:
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not token:
            raise SystemExit("GH_TOKEN is not set")
        user = fetch(login, token)
    s = summarise(user)
    generated = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    os.makedirs(out, exist_ok=True)
    for mode in PALETTES:
        with open(os.path.join(out, f"devlog-{mode}.svg"), "w") as f:
            f.write(panel(s, mode, generated))
    print(json.dumps({k: v for k, v in s.items() if k != "languages"}), s["languages"])


if __name__ == "__main__":
    main()
