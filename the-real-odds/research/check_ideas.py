"""Uniqueness gate: flag ideas that already have a popular video on the same story.

Usage: python3 check_ideas.py ideas.json search_results.json
Rule: KILL if a matching video has >=250k views, or >=100k views and is <2 years old.
A result "matches" if its title contains every word in the idea's key terms (case-insensitive).
"""
import json, re, sys
from collections import defaultdict

ideas = json.load(open(sys.argv[1]))
res = json.load(open(sys.argv[2]))


def views(r):
    v = r.get('view_count_exact') or r.get('view_count')
    if isinstance(v, (int, float)):
        return int(v)
    s = str(v or '').lower().replace(',', '').replace('views', '').strip()
    m = re.match(r'([\d.]+)\s*([kmb]?)', s)
    if not m:
        return 0
    return int(float(m.group(1)) * {'': 1, 'k': 1e3, 'm': 1e6, 'b': 1e9}[m.group(2)])


def age_years(r):
    s = str(r.get('published_at') or '').lower()
    m = re.match(r'(\d+)\s*(year|month|week|day|hour)', s)
    if not m:
        return 99
    n, u = int(m.group(1)), m.group(2)
    return n * {'year': 1, 'month': 1 / 12, 'week': 1 / 52, 'day': 1 / 365, 'hour': 0}[u]


byq = defaultdict(list)
for r in res:
    byq[r['search_keyword']].append(r)

out = []
for idea in ideas:
    keys = [k.lower() for k in idea['keys']]
    hits = {}
    for q in idea['q']:
        for r in byq.get(q, []):
            t = (r.get('title') or '').lower()
            if all(k in t for k in keys):
                hits[r.get('video_id') or t] = (views(r), age_years(r), r.get('publisher'), r.get('title'))
    hits = sorted(hits.values(), reverse=True)
    kill = [h for h in hits if h[0] >= 250_000 or (h[0] >= 100_000 and h[1] < 2)]
    out.append((idea['id'], 'KILL' if kill else 'PASS', hits[:3]))

for i, verdict, hits in sorted(out, key=lambda x: x[1] != 'PASS'):
    print(f'\n{verdict:4}  {i}')
    for v, a, p, t in hits:
        print(f'      {v:>10,}  {a:>4.1f}y  {p[:22]:22}  {t[:80]}')
