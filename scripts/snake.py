"""Refresh the snake panel from public GitHub, Codeforces and LeetCode data."""
from collections import Counter
import datetime as dt
import json
import re
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from pixels import *

HANDLE = 'Saudox'
SAVED = ROOT / 'data' / 'solves.json'
CAIRO = ZoneInfo('Africa/Cairo')
GOLD = ['', '#5f4e19', '#86701f', '#ad8d28', '#d3aa31']
SECONDS = 48


def fetch(url, body=None):
    headers = {'User-Agent': 'profile-readme/2.0', 'Accept-Language': 'en-US'}
    if body:
        headers |= {'Content-Type': 'application/json', 'Referer': 'https://leetcode.com/'}
        body = json.dumps(body).encode()
    with urlopen(Request(url, data=body, headers=headers), timeout=30) as r:
        return r.read().decode()


def github():
    """The headline total and daily counts that visitors see, private work included."""
    page = fetch(f'https://github.com/users/{HANDLE}/contributions')
    ids = dict(re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-[^"]+)"', page))
    counts = dict(re.findall(r'for="(contribution-day-component-[^"]+)"[^>]*>([\d,]+|No) contributions? on ', page))
    total = re.search(r'([\d,]+)\s+contributions?\s+in the last year', page)
    if not total or len(ids) < 360 or len(ids) != len(counts):
        raise ValueError('incomplete GitHub calendar')
    days = {dt.date.fromisoformat(d): int(counts[i].replace('No', '0').replace(',', '')) for d, i in sorted(ids.items())}
    return int(total[1].replace(',', '')), days


def codeforces(saved):
    """Add solves after the baseline. The API leaves out private groups, so older days stay as saved."""
    seen, days = set(), Counter()
    subs = json.loads(fetch(f'https://codeforces.com/api/user.status?handle={HANDLE}'))['result']
    for s in sorted(subs, key=lambda s: s['creationTimeSeconds']):
        key = s['problem'].get('contestId'), s['problem']['index']
        if s.get('verdict') == 'OK' and key not in seen:
            seen.add(key)
            days[dt.datetime.fromtimestamp(s['creationTimeSeconds'], CAIRO).date().isoformat()] += 1
    for day, n in days.items():
        if day > saved['baseline'] and n > saved['codeforces'].get(day, [0, 0])[1]:
            saved['codeforces'][day] = [min(n, 4), n]


def leetcode(saved, today):
    query = '''query($u: String!, $y: Int) { matchedUser(username: $u) {
        userCalendar(year: $y) { submissionCalendar }
        submitStatsGlobal { acSubmissionNum { difficulty count } } } }'''
    user = json.loads(fetch('https://leetcode.com/graphql/', {
        'query': query, 'variables': {'u': HANDLE.lower(), 'y': today.year}}))['data']['matchedUser']
    days = saved['leetcode']
    for stamp, n in json.loads(user['userCalendar']['submissionCalendar']).items():
        day = dt.datetime.fromtimestamp(int(stamp), dt.timezone.utc).date().isoformat()
        if day > saved['baseline']:
            days[day] = [1 if n < 3 else 2 if n < 6 else 3, days.get(day, [0, 0])[1]]
    total = next(r['count'] for r in user['submitStatsGlobal']['acSubmissionNum'] if r['difficulty'] == 'All')
    if total > saved['leetcode_total']:
        day = max(days)
        days[day][1] += total - saved['leetcode_total']
        saved['leetcode_total'] = total


def draw(total, contributions, saved):
    days = sorted(contributions)
    level, solved = {}, 0
    for d in days:
        marks = [saved[k].get(d.isoformat(), [0, 0]) for k in ('codeforces', 'leetcode')]
        level[d] = max(m[0] for m in marks)
        solved += sum(m[1] for m in marks)
    active = sum(1 for d in days if contributions[d] or level[d])
    solved = f'{int(solved + .01) // 10 * 10}+'

    out, x = px(28, 24, 'SAUDOX', 5.5, CREAM), 832
    for number, label, color in [(str(active), 'active days', CREAM), (solved, 'solved', YEL), (str(total), 'contributions', GREEN)]:
        out += px(x, 22, number, 3.6, color, 'end') + px(x, 54, label, 1.8, DIM, 'end')
        x -= max(wid(number, 3.6), wid(label, 1.8)) + 26

    # Down one week, up the next, then back to the start along the bottom edge.
    size, weeks = 15.2, -(-len(days) // 7)
    path = [(w, r) for w in range(weeks) for r in (range(7) if w % 2 == 0 else range(6, -1, -1))]
    loop = path + [(weeks - 1, r) for r in range(path[-1][1] + 1, 8)] + [(w, 7) for w in range(weeks - 2, -2, -1)] + [(-1, r) for r in range(6, -1, -1)]
    reached = {cell: i / len(loop) for i, cell in enumerate(path)}
    center = lambda cell: (28 + (cell[0] + .5) * size, 82 + (cell[1] + .5) * size)
    for i, d in enumerate(days):
        cell = divmod(i, 7)
        x, y = (round(v - 6, 1) for v in center(cell))
        out += R(x, y, 12, 12, CELL)
        n, p = contributions[d], level[d]
        if not (n or p):
            continue
        green = '#2c8f4a' if n < 3 else GREEN if n < 7 else '#8df0a4'
        if n and p:
            shape = f'<path fill="{green}" d="M{x} {y}h12l-12 12z"/><path fill="{GOLD[p]}" d="M{x + 12:g} {y}v12h-12z"/>'
        else:
            shape = R(x, y, 12, 12, green if n else GOLD[p])
        eaten = max(reached[cell], .0001)
        out += (f'<g>{shape}<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;{eaten:.4f};{min(eaten + .0005, .9999):.4f};1" '
                f'dur="{SECONDS}s" repeatCount="indefinite"/></g>')
    line = 'M' + 'L'.join('%.1f %.1f' % center(c) for c in loop) + 'z'
    for k in range(9, -1, -1):
        out += (f'<rect x="-6.5" y="-6.5" width="13" height="13" fill="{CREAM if k else RED}"><animateMotion path="{line}" '
                f'dur="{SECONDS}s" begin="{k * SECONDS / len(loop) - SECONDS:.3f}s" repeatCount="indefinite"/></rect>')

    x, y = 28, 211
    for label in ('GitHub', 'Problem solving', 'Both'):
        out += (f'<path fill="{GREEN}" d="M{x} {y}h12l-12 12z"/><path fill="{GOLD[4]}" d="M{x + 12} {y}v12h-12z"/>' if label == 'Both'
                else R(x, y, 12, 12, GREEN if label == 'GitHub' else GOLD[4])) + px(x + 20, y - .5, label, 1.8, CREAM)
        x = round(x + 42 + wid(label, 1.8))
    panel('snake', 860, 240, f'A snake eats a year of activity: {total} GitHub contributions, {solved} problems solved, {active} active days', out)
    print(f'{total} contributions, {solved} solved, {active} active days')


def main():
    saved = json.loads(SAVED.read_text())
    today = dt.datetime.now(CAIRO).date()
    for name, update in (('Codeforces', lambda: codeforces(saved)), ('LeetCode', lambda: leetcode(saved, today))):
        try:
            update()
        except Exception as error:
            print(f'::warning::{name} was unavailable, kept the saved days ({error})')
    draw(*github(), saved)
    oldest = (today - dt.timedelta(400)).isoformat()
    for k in ('codeforces', 'leetcode'):
        saved[k] = {d: v for d, v in sorted(saved[k].items()) if d >= oldest}
    SAVED.write_text(json.dumps(saved, indent=0, separators=(',', ':')) + '\n')


if __name__ == '__main__':
    main()
