#!/usr/bin/env python3
"""Generate self-hosted GitHub profile SVGs and update live repository spotlight."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USER", "krushannagori")
TOKEN = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
ROOT = Path(__file__).resolve().parents[2]
ASSETS_DIR = ROOT / "assets"
README_PATH = ROOT / "README.md"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    name
    login
    company
    location
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, orderBy: {field: PUSHED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        description
        url
        homepageUrl
        stargazerCount
        forkCount
        pushedAt
        primaryLanguage {
          name
          color
        }
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
    pullRequests(first: 1) { totalCount }
    issues(first: 1) { totalCount }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
      totalPullRequestContributions
      totalIssueContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
          }
        }
      }
    }
  }
}
"""


def fetch_github_data() -> dict:
    if TOKEN:
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {TOKEN}",
                "Content-Type": "application/json",
                "User-Agent": "krushannagori-profile-generator",
            },
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        if "errors" in payload:
            raise RuntimeError(f"GraphQL error: {payload['errors']}")
        return payload["data"]["user"]

    raise RuntimeError("GITHUB_TOKEN or GH_TOKEN is required to query GitHub GraphQL API.")


def compute_streaks(days: list[dict]) -> tuple[int, int, int]:
    """Return (current_streak, longest_streak, active_days)."""
    ordered = sorted(days, key=lambda d: d["date"])
    longest = 0
    running = 0
    active_days = 0
    for d in ordered:
        if d["contributionCount"] > 0:
            running += 1
            active_days += 1
            if running > longest:
                longest = running
        else:
            running = 0

    current = 0
    # Allow today to have 0 commits so an ongoing streak from yesterday isn't broken mid-day
    if ordered:
        idx = len(ordered) - 1
        if ordered[idx]["contributionCount"] == 0:
            idx -= 1
        while idx >= 0 and ordered[idx]["contributionCount"] > 0:
            current += 1
            idx -= 1

    return current, longest, active_days


def compute_grade(commits: int, prs: int, stars: int, repos: int) -> tuple[str, float]:
    score = min(100.0, commits * 0.25 + prs * 3.0 + stars * 4.0 + repos * 2.5)
    if score >= 85:
        return "S", score
    if score >= 70:
        return "A+", score
    if score >= 55:
        return "A", score
    if score >= 40:
        return "B+", score
    return "B", max(score, 25.0)


def render_header_svg(stats: dict) -> str:
    name = html.escape(stats["name"] or "Krishna Nagori")
    company = html.escape((stats.get("company") or "Infomerica").lstrip("@"))
    location = html.escape(stats.get("location") or "Hyderabad")
    repos_count = stats["repos_count"]
    total_contribs = stats["total_contribs"]
    streak = stats["current_streak"]
    best_streak = stats["longest_streak"]
    streak_label = f'STREAK <tspan fill="#fbbf24" font-weight="700">{streak}d</tspan>' if streak > 0 else f'BEST <tspan fill="#fbbf24" font-weight="700">{best_streak}d</tspan>'
    streak_tag = "ACTIVE" if streak > 0 else "STREAK"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 220" width="850" height="220" role="img" aria-label="{name} Developer Header">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0b1020"/>
      <stop offset="55%" stop-color="#111827"/>
      <stop offset="100%" stop-color="#0f172a"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6366f1"/>
      <stop offset="50%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <radialGradient id="glow1" cx="18%" cy="20%" r="45%">
      <stop offset="0%" stop-color="#6366f1" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#6366f1" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2" cx="85%" cy="80%" r="45%">
      <stop offset="0%" stop-color="#06b6d4" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#06b6d4" stop-opacity="0"/>
    </radialGradient>
    <pattern id="dotGrid" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="1" fill="#334155" opacity="0.45"/>
    </pattern>
  </defs>
  <style>
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", monospace; }}
    .sans {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
    .cursor {{ animation: blink 1.1s steps(2, start) infinite; }}
    .pulse {{ animation: pulseDot 2.2s ease-in-out infinite; }}
    .bar {{ stroke-dasharray: 850; stroke-dashoffset: 850; animation: drawBar 1.4s ease-out forwards; }}
    @keyframes blink {{ 0%, 49% {{ opacity: 1; }} 50%, 100% {{ opacity: 0; }} }}
    @keyframes pulseDot {{ 0%, 100% {{ opacity: 1; r: 4; }} 50% {{ opacity: 0.45; r: 5.5; }} }}
    @keyframes drawBar {{ to {{ stroke-dashoffset: 0; }} }}
  </style>

  <rect width="850" height="220" rx="16" fill="url(#bgGrad)"/>
  <rect width="850" height="220" rx="16" fill="url(#dotGrid)"/>
  <rect width="850" height="220" rx="16" fill="url(#glow1)"/>
  <rect width="850" height="220" rx="16" fill="url(#glow2)"/>
  <rect x="0.75" y="0.75" width="848.5" height="218.5" rx="15.5" fill="none" stroke="#1e293b" stroke-width="1.5"/>

  <!-- Top Terminal Chrome -->
  <circle cx="28" cy="24" r="5.5" fill="#f87171" opacity="0.9"/>
  <circle cx="46" cy="24" r="5.5" fill="#fbbf24" opacity="0.9"/>
  <circle cx="64" cy="24" r="5.5" fill="#34d399" opacity="0.9"/>
  <text x="86" y="28" class="mono" font-size="11.5" fill="#94a3b8">~/krushannagori — zsh</text>

  <!-- Live Status Pill -->
  <g transform="translate(565, 13)">
    <rect width="262" height="24" rx="12" fill="#0f172a" stroke="#1e293b" stroke-width="1"/>
    <circle cx="16" cy="12" r="4" fill="#34d399" class="pulse"/>
    <text x="28" y="16" class="mono" font-size="10.8" fill="#cbd5e1">{company} · {location}</text>
  </g>

  <!-- Accent Divider -->
  <line x1="20" y1="44" x2="830" y2="44" stroke="url(#accentGrad)" stroke-width="1.5" opacity="0.55" class="bar"/>

  <!-- Main Title & Terminal Prompt -->
  <text x="32" y="88" class="sans" font-size="36" font-weight="800" fill="#f8fafc" letter-spacing="-0.5">{name}</text>
  <text x="34" y="118" class="mono" font-size="14" fill="#38bdf8">$ whoami <tspan fill="#94a3b8">→</tspan> <tspan fill="#e2e8f0">Java 21 · Spring Boot · Microservices · AWS · Full-Stack</tspan><tspan class="cursor" fill="#34d399"> ▋</tspan></text>
  <text x="34" y="144" class="sans" font-size="13.5" fill="#94a3b8">Engineering resilient distributed backends, real-time platforms, and secure developer tools.</text>

  <!-- Bottom Interactive Telemetry Chips -->
  <g transform="translate(32, 166)">
    <rect width="170" height="32" rx="8" fill="#1e293b" fill-opacity="0.7" stroke="#334155" stroke-width="1"/>
    <text x="14" y="20.5" class="mono" font-size="11.5" fill="#94a3b8">REPOS <tspan fill="#f8fafc" font-weight="700">{repos_count}</tspan></text>
    <text x="92" y="20.5" class="mono" font-size="11.5" fill="#38bdf8">PUBLIC</text>
  </g>
  <g transform="translate(216, 166)">
    <rect width="205" height="32" rx="8" fill="#1e293b" fill-opacity="0.7" stroke="#334155" stroke-width="1"/>
    <text x="14" y="20.5" class="mono" font-size="11.5" fill="#94a3b8">1Y ACTIVITY <tspan fill="#34d399" font-weight="700">{total_contribs}</tspan></text>
    <text x="132" y="20.5" class="mono" font-size="11.5" fill="#64748b">CONTRIBS</text>
  </g>
  <g transform="translate(435, 166)">
    <rect width="176" height="32" rx="8" fill="#1e293b" fill-opacity="0.7" stroke="#334155" stroke-width="1"/>
    <text x="14" y="20.5" class="mono" font-size="11.5" fill="#94a3b8">{streak_label}</text>
    <text x="112" y="20.5" class="mono" font-size="11.5" fill="#f59e0b">{streak_tag}</text>
  </g>
  <g transform="translate(625, 166)">
    <rect width="193" height="32" rx="8" fill="#312e81" fill-opacity="0.55" stroke="#6366f1" stroke-width="1"/>
    <text x="16" y="20.5" class="mono" font-size="11.5" fill="#c7d2fe">⚡ AUTO-SYNCED VIA CI</text>
  </g>
</svg>
"""


def render_stats_svg(stats: dict) -> str:
    grade, score = compute_grade(
        stats["total_commits"], stats["total_prs"], stats["total_stars"], stats["repos_count"]
    )
    circumference = 2 * 3.14159265 * 38
    dash_offset = circumference * (1.0 - score / 100.0)

    rows = [
        ("Commits (1Y)", str(stats["total_commits"]), "#38bdf8"),
        ("Contributions (1Y)", str(stats["total_contribs"]), "#34d399"),
        ("Pull Requests", str(stats["total_prs"]), "#818cf8"),
        ("Total Stars", str(stats["total_stars"]), "#fbbf24"),
        ("Current / Best Streak", f"{stats['current_streak']}d / {stats['longest_streak']}d", "#f472b6"),
        ("Public Repos / Followers", f"{stats['repos_count']} / {stats['followers']}", "#a78bfa"),
    ]

    row_svg = []
    for i, (label, val, color) in enumerate(rows):
        y = 58 + i * 24
        row_svg.append(
            f'<g class="row" style="animation-delay:{0.08 * i:.2f}s">'
            f'<circle cx="28" cy="{y - 4}" r="3.5" fill="{color}"/>'
            f'<text x="42" y="{y}" class="sans" font-size="12.5" fill="#cbd5e1">{html.escape(label)}</text>'
            f'<text x="330" y="{y}" text-anchor="end" class="mono" font-size="12.5" font-weight="700" fill="#f8fafc">{html.escape(val)}</text>'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 495 215" width="495" height="215" role="img" aria-label="GitHub Stats">
  <defs>
    <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6366f1"/>
      <stop offset="50%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
  </defs>
  <style>
    .sans {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .ring {{ stroke-dasharray: {circumference:.2f}; stroke-dashoffset: {circumference:.2f}; animation: fillRing 1.3s ease-out forwards; }}
    .row {{ opacity: 0; animation: fadeIn 0.5s ease forwards; }}
    @keyframes fillRing {{ to {{ stroke-dashoffset: {dash_offset:.2f}; }} }}
    @keyframes fadeIn {{ to {{ opacity: 1; }} }}
  </style>
  <rect width="495" height="215" rx="14" fill="#0d1117" stroke="#30363d" stroke-width="1.2"/>
  <text x="24" y="30" class="sans" font-size="15" font-weight="700" fill="#818cf8">⚡ GitHub Telemetry</text>
  <text x="471" y="30" text-anchor="end" class="mono" font-size="11" fill="#64748b">@{html.escape(USERNAME)}</text>
  <line x1="24" y1="40" x2="471" y2="40" stroke="#21262d" stroke-width="1"/>

  {''.join(row_svg)}

  <!-- Score Ring -->
  <g transform="translate(415, 118)">
    <circle cx="0" cy="0" r="38" fill="none" stroke="#1e293b" stroke-width="7"/>
    <circle cx="0" cy="0" r="38" fill="none" stroke="url(#ringGrad)" stroke-width="7" stroke-linecap="round" transform="rotate(-90)" class="ring"/>
    <text x="0" y="6" text-anchor="middle" class="sans" font-size="22" font-weight="800" fill="#f8fafc">{html.escape(grade)}</text>
    <text x="0" y="56" text-anchor="middle" class="mono" font-size="10" fill="#94a3b8">ACTIVITY RANK</text>
  </g>
</svg>
"""


def render_top_langs_svg(langs: list[tuple[str, int, str]]) -> str:
    total = sum(size for _, size, _ in langs) or 1
    top = langs[:6]

    # Stacked progress bar segments (width = 447)
    bar_width = 447.0
    x_cursor = 24.0
    bar_segments = []
    for idx, (name, size, color) in enumerate(top):
        w = max(4.0, (size / total) * bar_width)
        if idx == len(top) - 1:
            w = max(2.0, (24.0 + bar_width) - x_cursor)
        bar_segments.append(
            f'<rect x="{x_cursor:.1f}" y="52" width="{w:.1f}" height="10" fill="{html.escape(color)}"/>'
        )
        x_cursor += w

    items_svg = []
    for i, (name, size, color) in enumerate(top):
        pct = (size / total) * 100.0
        col = i % 2
        row = i // 2
        x = 24 + col * 230
        y = 92 + row * 38
        fill_w = max(6.0, min(195.0, (pct / 100.0) * 195.0))
        items_svg.append(
            f'<g transform="translate({x}, {y})">'
            f'<circle cx="6" cy="-4" r="4.5" fill="{html.escape(color)}"/>'
            f'<text x="18" y="0" class="sans" font-size="12.5" font-weight="600" fill="#e2e8f0">{html.escape(name)}</text>'
            f'<text x="200" y="0" text-anchor="end" class="mono" font-size="11.5" fill="#94a3b8">{pct:.1f}%</text>'
            f'<rect x="0" y="8" width="200" height="5" rx="2.5" fill="#1e293b"/>'
            f'<rect x="0" y="8" width="{fill_w:.1f}" height="5" rx="2.5" fill="{html.escape(color)}" class="barFill"/>'
            f"</g>"
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 495 215" width="495" height="215" role="img" aria-label="Top Languages">
  <defs>
    <clipPath id="barClip">
      <rect x="24" y="52" width="447" height="10" rx="5"/>
    </clipPath>
  </defs>
  <style>
    .sans {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .barFill {{ transform-origin: left center; animation: growX 0.9s ease-out forwards; }}
    @keyframes growX {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
  </style>
  <rect width="495" height="215" rx="14" fill="#0d1117" stroke="#30363d" stroke-width="1.2"/>
  <text x="24" y="30" class="sans" font-size="15" font-weight="700" fill="#38bdf8">🧬 Language DNA</text>
  <text x="471" y="30" text-anchor="end" class="mono" font-size="11" fill="#64748b">BY CODE VOLUME</text>
  <g clip-path="url(#barClip)">
    {''.join(bar_segments)}
  </g>
  {''.join(items_svg)}
</svg>
"""


def render_activity_svg(days_30: list[dict]) -> str:
    counts = [d["contributionCount"] for d in days_30]
    dates = [d["date"] for d in days_30]
    max_c = max(counts) if counts and max(counts) > 0 else 1
    total_30 = sum(counts)
    peak_c = max(counts) if counts else 0

    chart_x0, chart_x1 = 56.0, 814.0
    chart_y0, chart_y1 = 58.0, 178.0
    w = chart_x1 - chart_x0
    h = chart_y1 - chart_y0

    n = max(len(counts), 2)
    pts = []
    for i, c in enumerate(counts):
        x = chart_x0 + (i / (n - 1)) * w
        y = chart_y1 - (c / max_c) * h
        pts.append((x, y, c, dates[i]))

    line_d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y, _, _ in pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f},{chart_y1:.1f} L {pts[0][0]:.1f},{chart_y1:.1f} Z"

    grid_lines = []
    for frac in (0.0, 0.5, 1.0):
        gy = chart_y1 - frac * h
        label = str(int(round(frac * max_c)))
        grid_lines.append(
            f'<line x1="{chart_x0}" y1="{gy:.1f}" x2="{chart_x1}" y2="{gy:.1f}" stroke="#21262d" stroke-dasharray="4 4"/>'
            f'<text x="{chart_x0 - 10}" y="{gy + 4:.1f}" text-anchor="end" class="mono" font-size="10.5" fill="#64748b">{label}</text>'
        )

    dots = []
    for idx, (x, y, c, _) in enumerate(pts):
        if c > 0 or idx == len(pts) - 1:
            r = "4.5" if idx == len(pts) - 1 else "2.8"
            fill = "#34d399" if idx == len(pts) - 1 else "#38bdf8"
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="#0d1117" stroke-width="1.5"/>')

    start_lbl = html.escape(dates[0][5:]) if dates else ""
    mid_lbl = html.escape(dates[len(dates) // 2][5:]) if dates else ""
    end_lbl = html.escape(dates[-1][5:]) if dates else ""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 220" width="850" height="220" role="img" aria-label="30-Day Contribution Pulse">
  <defs>
    <linearGradient id="areaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#6366f1" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="strokeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#818cf8"/>
      <stop offset="60%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
  </defs>
  <style>
    .sans {{ font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }}
    .lineAnim {{ stroke-dasharray: 1600; stroke-dashoffset: 1600; animation: drawLine 1.5s ease-out forwards; }}
    @keyframes drawLine {{ to {{ stroke-dashoffset: 0; }} }}
  </style>
  <rect width="850" height="220" rx="14" fill="#0d1117" stroke="#30363d" stroke-width="1.2"/>
  <text x="24" y="30" class="sans" font-size="15" font-weight="700" fill="#34d399">📈 30-Day Contribution Pulse</text>
  <text x="826" y="30" text-anchor="end" class="mono" font-size="11.5" fill="#94a3b8">TOTAL: <tspan fill="#f8fafc" font-weight="700">{total_30}</tspan> · PEAK: <tspan fill="#38bdf8" font-weight="700">{peak_c}/day</tspan></text>

  {''.join(grid_lines)}
  <path d="{area_d}" fill="url(#areaGrad)"/>
  <path d="{line_d}" fill="none" stroke="url(#strokeGrad)" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" class="lineAnim"/>
  {''.join(dots)}

  <text x="{chart_x0}" y="200" class="mono" font-size="10.5" fill="#64748b">{start_lbl}</text>
  <text x="{(chart_x0 + chart_x1) / 2:.1f}" y="200" text-anchor="middle" class="mono" font-size="10.5" fill="#64748b">{mid_lbl}</text>
  <text x="{chart_x1}" y="200" text-anchor="end" class="mono" font-size="10.5" fill="#34d399">Today ({end_lbl})</text>
</svg>
"""


FALLBACK_DESCRIPTIONS = {
    "kgmail": "Fullstack Gmail Clone with Smart FIFO Priority Queue (Spring Boot 3.4.5, Java 21, JWT)",
    "claudelocal": "Local React web client interface",
}


def build_live_repos_markdown(repos: list[dict]) -> str:
    candidates = [
        r for r in repos
        if r["name"].lower() != USERNAME.lower()
        and (r.get("description") or r["name"] in FALLBACK_DESCRIPTIONS)
    ]
    if len(candidates) < 6:
        seen = {r["name"] for r in candidates}
        candidates.extend(
            r for r in repos
            if r["name"].lower() != USERNAME.lower() and r["name"] not in seen
        )
    filtered = candidates[:6]
    lines = [
        "| Repository | Stack | Highlights | Stars | Updated |",
        "| :--- | :---: | :--- | :---: | :---: |",
    ]
    for r in filtered:
        name = r["name"]
        url = r["url"]
        lang = r["primaryLanguage"]["name"] if r.get("primaryLanguage") else "Multi"
        raw_desc = r.get("description") or FALLBACK_DESCRIPTIONS.get(name) or "Active engineering project"
        desc = raw_desc.replace("|", "\\|").strip()
        if len(desc) > 88:
            desc = desc[:85].rstrip() + "..."
        stars = r.get("stargazerCount", 0)
        pushed = r["pushedAt"][:10]
        lines.append(f"| [**{name}**]({url}) | `{lang}` | {desc} | ⭐ {stars} | `{pushed}` |")
    return "\n".join(lines)


def replace_section(content: str, marker: str, body: str) -> str:
    pattern = re.compile(
        rf"(<!-- {re.escape(marker)}:START -->).*?(<!-- {re.escape(marker)}:END -->)",
        re.DOTALL,
    )
    replacement = rf"\1\n{body}\n\2"
    if not pattern.search(content):
        return content
    return pattern.sub(replacement, content, count=1)


def main() -> None:
    user = fetch_github_data()
    contrib = user["contributionsCollection"]
    days = [
        day
        for week in contrib["contributionCalendar"]["weeks"]
        for day in week["contributionDays"]
    ]
    current_streak, longest_streak, _ = compute_streaks(days)

    repos = user["repositories"]["nodes"]
    total_stars = sum(r.get("stargazerCount", 0) for r in repos)

    lang_totals: dict[str, tuple[int, str]] = {}
    for repo in repos:
        for edge in repo.get("languages", {}).get("edges", []):
            lname = edge["node"]["name"]
            lcolor = edge["node"].get("color") or "#64748b"
            lsize = edge["size"]
            prev_size, prev_color = lang_totals.get(lname, (0, lcolor))
            lang_totals[lname] = (prev_size + lsize, prev_color)

    sorted_langs = sorted(
        [(k, v[0], v[1]) for k, v in lang_totals.items()],
        key=lambda item: item[1],
        reverse=True,
    )

    stats = {
        "name": user.get("name") or "Krishna Nagori",
        "company": user.get("company") or "Infomerica",
        "location": user.get("location") or "Hyderabad",
        "repos_count": user["repositories"]["totalCount"],
        "followers": user["followers"]["totalCount"],
        "total_stars": total_stars,
        "total_commits": contrib["totalCommitContributions"] + contrib["restrictedContributionsCount"],
        "total_contribs": contrib["contributionCalendar"]["totalContributions"],
        "total_prs": user["pullRequests"]["totalCount"],
        "current_streak": current_streak,
        "longest_streak": longest_streak,
    }

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    (ASSETS_DIR / "header-terminal.svg").write_text(render_header_svg(stats), encoding="utf-8")
    (ASSETS_DIR / "github-stats.svg").write_text(render_stats_svg(stats), encoding="utf-8")
    (ASSETS_DIR / "top-langs.svg").write_text(render_top_langs_svg(sorted_langs), encoding="utf-8")
    (ASSETS_DIR / "activity-graph.svg").write_text(render_activity_svg(days[-30:]), encoding="utf-8")

    if README_PATH.exists():
        readme = README_PATH.read_text(encoding="utf-8")
        readme = replace_section(readme, "LIVE-REPOS", build_live_repos_markdown(repos))
        now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
        readme = replace_section(readme, "LAST-UPDATED", f"<sub>🔄 Live telemetry & repo spotlight auto-synced: `{now_utc}`</sub>")
        README_PATH.write_text(readme, encoding="utf-8")

    print(f"Generated SVGs and updated profile for @{USERNAME}: {stats}")


if __name__ == "__main__":
    main()
