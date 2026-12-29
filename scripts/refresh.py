"""Build the two live profile panels for GitHub Pages."""
import datetime as dt
import json
import subprocess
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
    # GitHub limits each contributions collection to one year. Start at account creation.
    now = dt.datetime.now(dt.timezone.utc)
    years = range(2022, now.year + 1)
    periods = []
    for year in years:
        end = min(now, dt.datetime(year, 12, 31, 23, 59, 59, tzinfo=dt.timezone.utc))
        periods.append(f"""
            y{year}: contributionsCollection(
                from: "{year}-01-01T00:00:00Z", to: "{end:%Y-%m-%dT%H:%M:%SZ}"
            ) {{
                totalCommitContributions
                commitContributionsByRepository(maxRepositories: 100) {{
                    repository {{ id isPrivate owner {{ login }} }}
                }}
            }}""")
    query = """
        query($login: String!) {
          user(login: $login) {
            repositories(privacy: PUBLIC, ownerAffiliations: [OWNER]) { totalCount }
            contributionsCollection {
              commits: totalCommitContributions
              reviews: totalPullRequestReviewContributions
              prs: totalPullRequestContributions
              issues: totalIssueContributions
            }
            %s
          }
        }""" % ''.join(periods)
    response = subprocess.check_output([
        'gh', 'api', 'graphql', '-f', 'query=' + query, '-f', 'login=' + snake.HANDLE
    ], timeout=60)
    user = json.loads(response)['data']['user']
    commits = sum(user[f'y{year}']['totalCommitContributions'] for year in years)
    teams = set()
    for year in years:
        for item in user[f'y{year}']['commitContributionsByRepository']:
            repo = item['repository']
            if not repo['isPrivate'] and repo['owner']['login'].lower() != snake.HANDLE.lower():
                teams.add(repo['id'])
    rows = [('Commits', commits), ('Repos', user['repositories']['totalCount'] + len(teams)),
            ('Team repos', len(teams))]
    return percentages(user['contributionsCollection']), rows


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
