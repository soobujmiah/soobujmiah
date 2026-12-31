#!/usr/bin/env python3
"""Render GitHub's real contribution calendar as a subtly animated SVG."""
from __future__ import annotations
import json, os, sys, urllib.request
from datetime import date
from html import escape
from pathlib import Path

USERNAME = "soobujmiah"
WIDTH, HEIGHT, CELL, GAP, TOP = 1100, 195, 12, 5, 48
LEVELS = ("#101d2b", "#174c45", "#16866f", "#31c99e", "#8dffe0")

def graphql_calendar(token: str) -> dict:
    query = """query($login: String!) {
      user(login: $login) {
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks { contributionDays { date contributionCount weekday } }
          }
        }
      }
    }"""
    body = json.dumps({"query": query, "variables": {"login": USERNAME}}).encode()
    req = urllib.request.Request("https://api.github.com/graphql", data=body, headers={
        "Authorization": f"Bearer {token}", "Content-Type": "application/json",
        "Accept": "application/vnd.github+json", "User-Agent": "profile-contribution-calendar"
    }, method="POST")
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError(f"GitHub GraphQL errors: {result['errors']}")
    try:
        calendar = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]
        weeks = calendar["weeks"]
    except (KeyError, TypeError) as exc:
        raise RuntimeError("GitHub response lacks contribution calendar") from exc
    if not isinstance(weeks, list) or not 1 <= len(weeks) <= 54:
        raise RuntimeError("Unexpected contribution week count")
    for week in weeks:
        days = week.get("contributionDays", [])
        if len(days) != 7:
            raise RuntimeError("Contribution week must contain seven days")
        for day in days:
            if not isinstance(day.get("contributionCount"), int) or day["contributionCount"] < 0:
                raise RuntimeError("Invalid contribution count")
            date.fromisoformat(day["date"])
            if day.get("weekday") not in range(7):
                raise RuntimeError("Invalid weekday")
    return calendar

def level_for(count: int, maximum: int) -> int:
    if count <= 0: return 0
    if maximum <= 1: return 4
    ratio = count / maximum
    if ratio <= .25: return 1
    if ratio <= .5: return 2
    if ratio <= .75: return 3
    return 4

def render_svg(calendar: dict) -> str:
    weeks = calendar["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    maximum = max((d["contributionCount"] for d in days), default=0)
    total = int(calendar["totalContributions"])
    pitch = CELL + GAP
    grid_width = len(weeks) * pitch - GAP
    left = max(90, (WIDTH - grid_width) // 2)
    month_labels, prev_month = [], None
    for wi, week in enumerate(weeks):
        first = week["contributionDays"][0]
        month = first["date"][5:7]
        if month != prev_month:
            month_labels.append(f'<text x="{left + wi*pitch}" y="39" class="month">{escape(date.fromisoformat(first["date"]).strftime("%b"))}</text>')
            prev_month = month
    start, end = days[0]["date"], days[-1]["date"]
    out = [
      f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title desc">',
      '<title id="title">GitHub contribution calendar for soobujmiah</title>',
      '<desc id="desc">Real daily GitHub contribution counts. Cell fills preserve contribution levels; active cells receive a subtle animated outline pulse.</desc>',
      '<defs><linearGradient id="edge" x1="0" y1="0" x2="1" y2="0"><stop stop-color="#43f5c5"/><stop offset="1" stop-color="#9d7cff"/></linearGradient>',
      '<filter id="soft-glow" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="1.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>',
      '<rect width="1100" height="195" rx="14" fill="#07131e" stroke="#1b3c4a"/>',
      '<text x="26" y="27" class="heading">CONTRIBUTION MATRIX</text>',
      f'<text x="1074" y="27" text-anchor="end" class="total">{total:,} contributions · {escape(start)} — {escape(end)}</text>',
      '<g font-family="ui-monospace, SFMono-Regular, Menlo, monospace">'
    ]
    for row, label in enumerate(("", "Mon", "", "Wed", "", "Fri", "")):
        if label:
            out.append(f'<text x="{left-22}" y="{TOP+row*pitch+10}" text-anchor="end" class="weekday">{label}</text>')
    out.extend(month_labels)
    for wi, week in enumerate(weeks):
        for day in week["contributionDays"]:
            row, count = day["weekday"], day["contributionCount"]
            x, y = left + wi*pitch, TOP + row*pitch
            out.append(f'<g><title>{escape(day["date"])}: {count} contributions</title><rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5" fill="{LEVELS[level_for(count, maximum)]}" stroke="#294153" stroke-width=".65"/>')
            if count:
                delay = ((wi*7+row) % 29) * .11
                duration = 2.2 + ((wi+row) % 5) * .32
                out.append(f'<rect x="{x-1}" y="{y-1}" width="{CELL+2}" height="{CELL+2}" rx="3" fill="none" stroke="#baffef" stroke-width="1.1" filter="url(#soft-glow)" stroke-opacity=".12"><animate attributeName="stroke-opacity" values=".08;.88;.08" dur="{duration:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite"/><animate attributeName="stroke-width" values=".8;1.8;.8" dur="{duration:.2f}s" begin="{delay:.2f}s" repeatCount="indefinite"/></rect>')
            out.append("</g>")
    lx, ly = left + grid_width - 140, 177
    out.append(f'<text x="{lx-44}" y="{ly+9}" class="weekday">LESS</text>')
    for i, color in enumerate(LEVELS):
        out.append(f'<rect x="{lx+i*18}" y="{ly}" width="12" height="12" rx="2.5" fill="{color}" stroke="#294153" stroke-width=".5"/>')
    out.extend([f'<text x="{lx+104}" y="{ly+9}" class="weekday">MORE</text>', '</g>',
      '<style>.heading{font-size:12px;font-weight:700;letter-spacing:2px;fill:#d9fff6}.total{font-size:10px;fill:#9eb8c9}.month{font-size:9px;fill:#86a6b8}.weekday{font-size:8px;fill:#7894a7}</style>', '</svg>'])
    return "".join(out)

def main():
    token = os.environ.get("GITHUB_TOKEN")
    if not token: raise RuntimeError("GITHUB_TOKEN is required")
    output = Path(sys.argv[1] if len(sys.argv)>1 else "assets/contribution-calendar.svg")
    calendar = graphql_calendar(token)
    svg = render_svg(calendar)
    if "<svg " not in svg or svg.count("<rect") < 365:
        raise RuntimeError("Generated SVG failed structural validation")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(svg + "\n", encoding="utf-8")
    print(f"Generated {output}: {calendar['totalContributions']} contributions, {len(calendar['weeks'])} weeks")

if __name__ == "__main__":
    main()
