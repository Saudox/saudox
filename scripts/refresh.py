"""Build the two live profile panels for GitHub Pages."""
import datetime as dt
import json
import os
from xml.etree import ElementTree

import cards
import pixels
import snake

STATE = pixels.ROOT / '.state' / 'solves.json'
SEED = pixels.ROOT / 'data' / 'solves.json'
SITE = pixels.ROOT / '_site'


def percentages(counts):
    """Round the largest remainders up so the four labels add up to 100%."""
    total = sum(counts.values())
    if not total:
        return dict.fromkeys(counts, 0)
    result = {k: n * 100 // total for k, n in counts.items()}
    order = sorted(counts, key=lambda k: counts[k] * 100 % total, reverse=True)
    for key in order[:100 - sum(result.values())]:
        result[key] += 1
    return result


def github_scores():
    # The local refresh supplies counts only. Pages never needs access to private repos.
    data = json.loads(os.environ['PROFILE_SCORES'])
    keys = {'commits', 'repos', 'teams', 'recent', 'reviews', 'prs', 'issues'}
    if (set(data) != keys or any(type(n) is not int or n < 0 for n in data.values())
            or data['teams'] > data['repos'] or data['recent'] > data['commits']):
        raise ValueError('Invalid profile counts')
    share = percentages(dict(commits=data['recent'], reviews=data['reviews'],
                             issues=data['issues'], prs=data['prs']))
    rows = [('Commits', data['commits']), ('Repos', data['repos']), ('Team repos', data['teams'])]
    return share, rows


def main():
    saved = json.loads((STATE if STATE.exists() else SEED).read_text())
    today = dt.datetime.now(snake.CAIRO).date()
    share, rows = github_scores()
    total, days = snake.github()
    for name, update in (('Codeforces', snake.codeforces),
                         ('LeetCode', lambda data: snake.leetcode(data, today))):
        try:
            update(saved)
        except Exception as error:
            print(f'::warning::{name} unavailable, keeping saved results ({error})')

    rows.append(('Solved on CF', f"{saved.get('cf_total', 800)}+"))
    SITE.mkdir(exist_ok=True)
    pixels.ASSETS = SITE
    snake.draw(total, days, saved)
    cards.stats(share, rows)
    for name in ('snake', 'stats'):
        root = ElementTree.parse(SITE / f'{name}.svg').getroot()
        print(root.findtext('{http://www.w3.org/2000/svg}title'))

    oldest = (today - dt.timedelta(days=400)).isoformat()
    for key in ('codeforces', 'leetcode'):
        saved[key] = {d: v for d, v in saved[key].items() if d >= oldest}
    STATE.parent.mkdir(exist_ok=True)
    STATE.write_text(json.dumps(saved) + '\n')


if __name__ == '__main__':
    main()
