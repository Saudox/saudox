"""Update the four profile charts using public data and the Python standard library."""

from collections import Counter
from html import escape
import json
import math
from pathlib import Path
import re
import time
from urllib.request import Request, urlopen
from xml.etree import ElementTree

HANDLE = "Saudox"
ASSETS = Path(__file__).resolve().parents[1] / "assets"
CREAM = "#fff4e4"
MUTED = "#c1bed7"
GOLD = "#ffcb81"
PINK = "#fa819f"
MINT = "#66e3cf"
LILAC = "#ac9bff"
FONT = 'font-family="Inter,DejaVu Sans,Arial,sans-serif"'


def fetch(url, body=None):
    headers = {"User-Agent": f"{HANDLE}-profile/1.0", "Accept-Language": "en-US"}
    data = None
    if body:
        headers.update({"Content-Type": "application/json",
                        "Referer": f"https://leetcode.com/u/{HANDLE}/"})
        data = json.dumps(body).encode()
    with urlopen(Request(url, data=data, headers=headers), timeout=18) as response:
        return response.read().decode()


def card(height, title, content):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="{height}" viewBox="0 0 480 {height}" role="img" {FONT}>
<title>{escape(title)}</title>
<defs>
<linearGradient id="panel" x2="0.9" y2="1"><stop stop-color="#1e203f"/><stop offset="1" stop-color="#10142d"/></linearGradient>
<linearGradient id="glow" x2="0" y2="1"><stop stop-color="#fc8599" stop-opacity=".50"/><stop offset="1" stop-color="#fc8599" stop-opacity="0"/></linearGradient>
<linearGradient id="line"><stop stop-color="#ff849a"/><stop offset="1" stop-color="#ffda91"/></linearGradient>
</defs>
<rect x="1" y="1" rx="19" width="478" height="{height-2}" fill="url(#panel)" stroke="#37365b" stroke-width="2"/>
{content}
</svg>
'''


def text(x, y, value, size=20, color=CREAM, weight=600, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>\n')


def rect(x, y, w, h, color, radius=0):
    return (f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
            f'rx="{radius}" fill="{color}"/>\n')


def heading(label, icon):
    arrow = '<path d="M437 45l13-13m-13 0h13v13" fill="none" stroke="#aaa6ce" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>'
    return icon + text(70, 48, label, 26, CREAM, 700) + arrow


def codeforces():
    base = "https://codeforces.com/api/user."
    results = json.loads(fetch(base + "rating?handle=" + HANDLE))["result"]
    ratings = [int(r["newRating"]) for r in results]
    time.sleep(2.2)
    user = json.loads(fetch(base + "info?handles=" + HANDLE))["result"][0]
    if user["handle"].casefold() != HANDLE.casefold() or not ratings:
        raise ValueError("Missing rating history")
    rank = user["rank"].title()
    rating = int(user["rating"])
    icon = "".join(rect(x, 53-h, 9, h, c, 2) for x, h, c in [
        (27, 20, GOLD), (39, 31, "#7cbaff"), (51, 14, PINK)])
    svg = heading("Codeforces", icon)
    svg += text(26, 117, f"{rating:,}", 57, CREAM, 700)
    svg += text(451, 95, rank, 23, MINT, 700, "end")
    svg += text(451, 122, f"{len(ratings)} contests", 22, MUTED, 500, "end")
    low, high = min(ratings), max(ratings)
    for y in (153, 193, 233):
        svg += f'<path d="M29 {y}H451" stroke="#3a395c" stroke-dasharray="4 6"/>'
    points = [(30+418*i/max(1,len(ratings)-1), 232-78*(n-low)/max(1,high-low))
              for i,n in enumerate(ratings)]
    path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x,y in points)
    svg += f'<path d="{path} V246H30Z" fill="url(#glow)"/>'
    svg += f'<path d="{path}" fill="none" stroke="url(#line)" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
    x,y = points[-1]
    svg += f'<circle cx="{x}" cy="{y}" r="12" fill="#ffce8340"/><circle cx="{x}" cy="{y}" r="5.5" fill="{GOLD}"/>'
    svg += text(28, 269, "Rating history", 21, MUTED, 500)
    svg += text(452, 269, f'Peak {int(user["maxRating"]):,}', 21, GOLD, 600, "end")
    return card(290, f"Codeforces · {rating} · {rank} · {len(ratings)} contests", svg)


def leetcode():
    query = """query stats($name: String!) {
        matchedUser(username: $name) {
          username
          submitStatsGlobal { acSubmissionNum { difficulty count } }
        }
    }"""
    payload = {"query": query, "variables": {"name": HANDLE}}
    user = json.loads(fetch("https://leetcode.com/graphql/", payload))["data"]["matchedUser"]
    counts = {r["difficulty"]: int(r["count"]) for r in user["submitStatsGlobal"]["acSubmissionNum"]}
    levels = [("Easy", MINT), ("Medium", GOLD), ("Hard", PINK)]
    total = counts["All"]
    if (user["username"].casefold() != HANDLE.casefold() or total <= 0
            or sum(counts[k] for k,_ in levels) != total):
        raise ValueError("Incomplete LeetCode data")
    icon = ('<path d="M48 23L32 39Q28 44 33 49L38 54Q44 59 51 52" stroke="#ffbc66" stroke-width="5" fill="none" stroke-linecap="round"/>'
            '<path d="M39 32Q45 26 52 33M45 43H58" fill="none" stroke="#fff0de" stroke-width="5" stroke-linecap="round"/>')
    svg = heading("LeetCode", icon)
    radius = 78
    circumference = 2*math.pi*radius
    offset = 0
    for i,(label,color) in enumerate(levels):
        count = counts[label]
        arc = count/total*circumference
        if arc:
            svg += (f'<circle cx="125" cy="175" r="{radius}" stroke="{color}" fill="none" stroke-width="14" '
                    f'stroke-dasharray="{max(.1,arc-6):.3f} {circumference:.3f}" stroke-dashoffset="{-offset:.3f}" transform="rotate(-88 125 175)"/>')
        offset += arc
        y = 114+i*61
        svg += text(245, y, label, 23, MUTED, 500)
        svg += text(450, y, count, 23, color, 700, "end")
        svg += rect(245, y+12, 205, 7, "#363959", 3.5)
        svg += rect(245, y+12, 205*count/total, 7, color, 3.5)
    svg += text(125, 183, f"{total:,}", 50 if total<1000 else 36, CREAM, 700, "middle")
    svg += text(125, 211, "solved", 23, MUTED, 500, "middle")
    return card(290, f'LeetCode · {total} solved, {counts["Easy"]} easy, {counts["Medium"]} medium, {counts["Hard"]} hard', svg)


def github():
    # Read the signed-out calendar so that the numbers match the public profile.
    page = fetch(f"https://github.com/users/{HANDLE}/contributions")
    total = re.search(r"([\d,]+)\s+contributions?\s+in the last year", page)
    days = dict(re.findall(r'data-date="([0-9-]+)" id="(contribution-day-component-[^"]+)"', page))
    values = dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>([\d,]+|No) contributions? on ', page))
    if total is None or len(days) < 360 or len(days)!=len(values):
        raise ValueError("Incomplete contribution calendar")
    count = int(total[1].replace(",", ""))
    series = [int(values[days[day]].replace("No","0").replace(",","")) for day in sorted(days)]
    weeks = [sum(series[i:i+7]) for i in range(len(series)-364, len(series), 7)]
    icon = ('<g stroke="#b3a6ff" stroke-width="3" stroke-linecap="round" fill="none">'
            '<path d="M34 31V47M35 42Q51 42 51 33"/>'
            '<circle cx="34" cy="27" r="4"/><circle cx="34" cy="51" r="4"/><circle cx="51" cy="29" r="4"/></g>')
    svg = heading("GitHub", icon)
    svg += text(26, 110, f"{count:,}", 49, CREAM, 700)
    svg += text(450, 88, "contributions", 23, LILAC, 700, "end")
    svg += text(450, 113, "in the last year", 21, MUTED, 500, "end")
    for i,n in enumerate(weeks):
        height = 4+round(52*math.sqrt(n/max(1,max(weeks))))
        color = "#424163" if not n else (GOLD if n==max(weeks) else LILAC)
        svg += rect(28+i*8.2,187-height,5.7,height,color,2)
    return card(211, f"GitHub · {count} contributions in the last year · weekly activity", svg)


def languages():
    # Only original public repositories. Never include the profile generator itself.
    base = "https://api.github.com"
    totals = Counter()
    page = 1
    while True:
        repos = json.loads(fetch(f"{base}/users/{HANDLE}/repos?type=owner&per_page=100&page={page}"))
        for repo in repos:
            if repo["private"] or repo["fork"] or repo["name"].casefold()==HANDLE.casefold():
                continue
            totals.update(json.loads(fetch(f"{base}/repos/{HANDLE}/{repo['name']}/languages")))
        if len(repos) < 100:
            break
        page += 1
    if len(totals)<3:
        raise ValueError("Missing language data")
    total = sum(totals.values())
    parts = totals.most_common(3)
    parts.append(("Other", total-sum(n for _,n in parts)))
    icon = '<path d="M35 31L26 39L35 47M50 31L59 39L50 47M46 24L39 54" fill="none" stroke="#72e2d5" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'
    svg = heading("Public code", icon)
    x = 27
    summaries = []
    for i,((label,n),color) in enumerate(zip(parts,[PINK,MINT,GOLD,LILAC])):
        span = n/total*417
        svg += rect(x, 78, span, 18, color, 3)
        x += span + 3
        lx, ly = 30+(i%2)*222, 136+(i//2)*40
        svg += rect(lx,ly-13,12,12,color,3)
        svg += text(lx+21,ly,label,21,CREAM,600)
        svg += text(lx+195,ly,f"{n/total:.1%}",20,MUTED,500,"end")
        summaries.append(f"{label} {n/total:.1%}")
    return card(211, "Language share by bytes, excluding forks and this profile · "+", ".join(summaries), svg)


def update():
    failed = []
    for render in (codeforces, leetcode, github, languages):
        name = render.__name__
        for attempt in range(3):
            try:
                svg = render()
                ElementTree.fromstring(svg)
                destination = ASSETS / f"{name}.svg"
                if not destination.exists() or destination.read_text() != svg:
                    destination.write_text(svg)
                    print(f"Updated {name}")
                break
            except Exception as exc:
                print(f"{name}: {type(exc).__name__} · {exc}")
                if attempt == 2:
                    failed.append(name)
                else:
                    time.sleep(4*(attempt+1))
    if failed:
        raise SystemExit("Kept the previous charts for " + ", ".join(failed))


if __name__ == "__main__":
    update()
