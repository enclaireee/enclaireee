#!/usr/bin/env python3
"""Regenerates assets/stats-dark.svg and assets/stats-light.svg from GitHub GraphQL API."""
import json
import os
import urllib.request
from collections import Counter

USER = "enclaireee"
TOKEN = os.environ.get("GITHUB_TOKEN", "")

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { totalContributions }
      totalCommitContributions
      totalPullRequestContributions
    }
    repositories(first: 100, privacy: PUBLIC, isFork: false, ownerAffiliations: OWNER) {
      nodes {
        name
        isArchived
        primaryLanguage { name }
      }
    }
  }
}
"""

def fetch_data():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode("utf-8"),
        headers={
            "Authorization": f"bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "enclaireee-profile-stats",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if "errors" in payload:
        raise RuntimeError(payload["errors"])
    u = payload["data"]["user"]
    cc = u["contributionsCollection"]
    repos = [r for r in u["repositories"]["nodes"] if not r["isArchived"] and r["name"] != USER]
    counts = Counter((r["primaryLanguage"]["name"] if r["primaryLanguage"] else "Other") for r in repos)
    return (
        cc["contributionCalendar"]["totalContributions"],
        cc["totalCommitContributions"],
        cc["totalPullRequestContributions"],
        len(repos),
        counts.most_common(7),
    )

def make_stats(theme, contribs, commits, prs, active_repos, lang_counts):
    colors = {
        "TypeScript": "#3178c6" if theme == "light" else "#58a6ff",
        "Swift": "#e85d38" if theme == "light" else "#f0883e",
        "Python": "#3572a5" if theme == "light" else "#4e94ce",
        "Jupyter Notebook": "#da5b0b" if theme == "light" else "#d29922",
        "JavaScript": "#b89b00" if theme == "light" else "#e3b341",
        "C++": "#c84673" if theme == "light" else "#db61a2",
        "GDScript": "#355570" if theme == "light" else "#79a1c4",
        "Other": "#6e7781" if theme == "light" else "#6e7681",
    }
    if theme == "dark":
        bg, border, div = "#0d1117", "#262c36", "#21262d"
        title, sub, muted, bar_bg = "#f0f6fc", "#8b949e", "#6e7681", "#161b22"
    else:
        bg, border, div = "#fafbfc", "#d0d7de", "#e1e4e8"
        title, sub, muted, bar_bg = "#1f2328", "#57606a", "#6e7781", "#eaeef2"

    W, H = 900, 146
    metrics = [
        (f"{contribs}", "CONTRIBUTIONS (1Y)"),
        (f"{commits}", "COMMITS"),
        (f"{prs}", "PULL REQUESTS"),
        (f"{active_repos}", "ACTIVE PUBLIC REPOS"),
    ]
    metric_svg = []
    col_w = (W - 64) / 4
    for i, (val, label) in enumerate(metrics):
        x = 32 + i * col_w
        if i > 0:
            metric_svg.append(f'<line x1="{x-14:.1f}" y1="26" x2="{x-14:.1f}" y2="66" stroke="{div}" stroke-width="1"/>')
        metric_svg.append(f'<text x="{x:.1f}" y="49" class="sans" font-size="24" font-weight="700" fill="{title}" letter-spacing="-0.02em">{val}</text>')
        metric_svg.append(f'<text x="{x:.1f}" y="66" class="mono" font-size="9.5" fill="{muted}" letter-spacing="0.08em">{label}</text>')

    total = sum(c for _, c in lang_counts) or 1
    bar_x, bar_y, bar_w, bar_h = 32, 92, W - 64, 9
    seg_svg = [f'<rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4.5" fill="{bar_bg}"/>']
    cur, gap = bar_x, 2
    for idx, (lang, cnt) in enumerate(lang_counts):
        w = (cnt / total) * bar_w
        seg_w = max(w - (gap if idx < len(lang_counts) - 1 else 0), 4)
        col = colors.get(lang, colors["Other"])
        seg_svg.append(f'<rect x="{cur:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" rx="2" fill="{col}"/>')
        cur += w

    legend_svg = []
    lx = 32
    for lang, cnt in lang_counts:
        pct = round((cnt / total) * 100)
        display_lang = "Jupyter" if lang == "Jupyter Notebook" else lang
        col = colors.get(lang, colors["Other"])
        label = f"{display_lang} {pct}%"
        legend_svg.append(f'<circle cx="{lx+4}" cy="122" r="3.5" fill="{col}"/>')
        legend_svg.append(f'<text x="{lx+12}" y="125.5" class="mono" font-size="10" fill="{sub}">{label}</text>')
        lx += 20 + len(label) * 6.9 + 14

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">
  <defs>
    <clipPath id="bar-clip-{theme}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="4.5"/>
    </clipPath>
    <style>
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="{bg}" stroke="{border}"/>
  {"".join(metric_svg)}
  <g clip-path="url(#bar-clip-{theme})">
    {"".join(seg_svg)}
  </g>
  {"".join(legend_svg)}
  <text x="{W-32}" y="125.5" text-anchor="end" class="mono" font-size="9.5" fill="{muted}" letter-spacing="0.06em">BY REPO COUNT</text>
</svg>
"""

if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("GITHUB_TOKEN is required")
    data = fetch_data()
    os.makedirs("assets", exist_ok=True)
    for theme in ("dark", "light"):
        with open(f"assets/stats-{theme}.svg", "w", encoding="utf-8") as f:
            f.write(make_stats(theme, *data))
    print("Updated stats SVGs:", data)
