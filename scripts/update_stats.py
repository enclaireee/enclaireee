#!/usr/bin/env python3
"""Regenerates assets/activity-dark.svg and assets/activity-light.svg from GitHub GraphQL API."""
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
            "User-Agent": "enclaireee-profile-activity",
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

def make_activity_svg(theme, contribs, commits, prs, active_repos, lang_counts):
    if theme == "light":
        bg_a, bg_b = "#f8f6f2", "#eee9e0"
        border, div = "#e2dbd0", "#dfd7cb"
        ink, sub, muted = "#1d1a17", "#574f46", "#7a7166"
        rule, bar_bg = "#c08f69", "#e6dfd5"
        ridge, ridge_rim, grain_op = "#dfd7cb", "#f5f1eb", "0.022"
        colors = {
            "TypeScript": "#4f667a",
            "Swift": "#c07f5b",
            "Python": "#6c806d",
            "Jupyter Notebook": "#b89c78",
            "JavaScript": "#cdbf9f",
            "C++": "#8c6d73",
            "GDScript": "#9ca2a8",
            "Other": "#b3aba0",
        }
    else:
        bg_a, bg_b = "#0d1117", "#151a22"
        border, div = "#242a34", "#252c36"
        ink, sub, muted = "#f3eee6", "#b5afa5", "#837f78"
        rule, bar_bg = "#d0b18c", "#1d232c"
        ridge, ridge_rim, grain_op = "#1b212b", "#394454", "0.030"
        colors = {
            "TypeScript": "#8ca4bd",
            "Swift": "#d49a76",
            "Python": "#8fa691",
            "Jupyter Notebook": "#cbb08a",
            "JavaScript": "#a39880",
            "C++": "#b39198",
            "GDScript": "#64707d",
            "Other": "#525b66",
        }

    W, H = 900, 172
    bg_wave1 = "M 540 172 C 630 144, 710 156, 785 118 C 835 92, 875 100, 900 112 L 900 172 Z"
    bg_wave1_rim = "M 540 172 C 630 144, 710 156, 785 118 C 835 92, 875 100, 900 112"

    metrics = [
        (f"{contribs}", "Contributions · 1Y"),
        (f"{commits}", "Commits"),
        (f"{prs}", "Pull requests"),
        (f"{active_repos}", "Active repositories"),
    ]
    metric_svg = []
    col_w = (W - 116) / 4
    for i, (val, label) in enumerate(metrics):
        x = 58 + i * col_w
        if i > 0:
            metric_svg.append(f'<line x1="{x - 24:.1f}" y1="36" x2="{x - 24:.1f}" y2="78" stroke="{div}" stroke-width="1"/>')
        metric_svg.append(f'<text x="{x:.1f}" y="62" class="display" font-size="33" font-weight="400" fill="{ink}" letter-spacing="-0.015em">{val}</text>')
        metric_svg.append(f'<text x="{x:.1f}" y="81" class="sans" font-size="11.5" font-weight="400" fill="{sub}" letter-spacing="0.01em">{label}</text>')

    divider_rule = f'<line x1="58" y1="103" x2="{W - 58}" y2="103" stroke="{div}" stroke-width="1"/>'
    accent_notch = f'<line x1="58" y1="103" x2="94" y2="103" stroke="{rule}" stroke-width="1.5" stroke-linecap="round"/>'

    total = sum(c for _, c in lang_counts) or 1
    bar_x, bar_y, bar_w, bar_h = 58, 120, W - 116, 6
    seg_svg = [f'<rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="3" fill="{bar_bg}"/>']
    cur, gap = bar_x, 3
    for idx, (lang, cnt) in enumerate(lang_counts):
        w = (cnt / total) * bar_w
        seg_w = max(w - (gap if idx < len(lang_counts) - 1 else 0), 5)
        col = colors.get(lang, colors["Other"])
        seg_svg.append(f'<rect x="{cur:.2f}" y="{bar_y}" width="{seg_w:.2f}" height="{bar_h}" rx="3" fill="{col}"/>')
        cur += w

    legend_svg = []
    lx = 58
    for lang, cnt in lang_counts:
        pct = round((cnt / total) * 100)
        display_lang = "Jupyter" if lang == "Jupyter Notebook" else lang
        col = colors.get(lang, colors["Other"])
        label = f"{display_lang} {pct}%"
        legend_svg.append(f'<circle cx="{lx + 3.5}" cy="146" r="3.2" fill="{col}"/>')
        legend_svg.append(f'<text x="{lx + 11.5}" y="149.5" class="sans" font-size="11" fill="{sub}">{label}</text>')
        lx += 16 + len(label) * 6.4 + 16

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" fill="none">
  <defs>
    <clipPath id="card-{theme}">
      <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12"/>
    </clipPath>
    <clipPath id="bar-{theme}">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="3"/>
    </clipPath>
    <linearGradient id="bg-{theme}" x1="0" y1="0" x2="{W}" y2="{H}" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="{bg_a}"/>
      <stop offset="100%" stop-color="{bg_b}"/>
    </linearGradient>
    <filter id="grain-{theme}" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" seed="7" result="noise"/>
      <feColorMatrix type="saturate" values="0" in="noise" result="mono"/>
      <feComponentTransfer in="mono">
        <feFuncA type="linear" slope="{grain_op}"/>
      </feComponentTransfer>
    </filter>
    <style>
      .display {{ font-family: Baskerville, "Iowan Old Style", "Palatino Linotype", Georgia, serif; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", "Segoe UI", Arial, sans-serif; }}
    </style>
  </defs>
  <g clip-path="url(#card-{theme})">
    <rect width="{W}" height="{H}" fill="url(#bg-{theme})"/>
    <path d="{bg_wave1}" fill="{ridge}" opacity="0.55"/>
    <path d="{bg_wave1_rim}" stroke="{ridge_rim}" stroke-width="1" opacity="0.35"/>
    <rect width="{W}" height="{H}" filter="url(#grain-{theme})"/>
  </g>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" stroke="{border}" stroke-width="1"/>
  {"".join(metric_svg)}
  {divider_rule}
  {accent_notch}
  <g clip-path="url(#bar-{theme})">
    {"".join(seg_svg)}
  </g>
  {"".join(legend_svg)}
  <text x="{W - 58}" y="149.5" text-anchor="end" class="sans" font-size="10.5" fill="{muted}" letter-spacing="0.02em">by repository</text>
</svg>
"""

if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("GITHUB_TOKEN is required")
    data = fetch_data()
    os.makedirs("assets", exist_ok=True)
    for theme in ("dark", "light"):
        with open(f"assets/activity-{theme}.svg", "w", encoding="utf-8") as f:
            f.write(make_activity_svg(theme, *data))
    print("Updated activity SVGs:", data)
