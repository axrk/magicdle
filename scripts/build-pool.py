#!/usr/bin/env python3
"""Rebuild pool.json: every Standard-legal paper card, most popular (EDHREC rank) first.

Run from the repo root:  python3 scripts/build-pool.py
Note: the daily card is picked from this list, so rebuilding it changes which card
future days map to. Rebuild occasionally (new sets, rotation), not every day.
"""
import json, time, urllib.parse, urllib.request, datetime

QUERY = 'game:paper legal:standard -t:basic -is:funny'

def get(url):
    time.sleep(0.12)  # stay well under Scryfall's rate limit
    req = urllib.request.Request(url, headers={'User-Agent': 'mtgdle-pool-builder/1.0', 'Accept': 'application/json'})
    return json.load(urllib.request.urlopen(req))

url = 'https://api.scryfall.com/cards/search?q=' + urllib.parse.quote(QUERY) + '&order=edhrec&unique=cards'
names = []
while url:
    page = get(url)
    names += [c['name'] for c in page['data']]
    url = page.get('next_page')

with open('pool.json', 'w') as f:
    json.dump({'generated': datetime.date.today().isoformat(), 'query': QUERY, 'names': names}, f, ensure_ascii=False, separators=(',', ':'))
print(f'wrote pool.json with {len(names)} cards')
