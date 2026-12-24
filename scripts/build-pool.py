#!/usr/bin/env python3
"""Rebuild pool.json: Standard-legal paper cards worth at least MIN_EUR, most popular (EDHREC rank) first.

Run from the repo root:  python3 scripts/build-pool.py [--min-eur 1]

"Worth" is the cheapest non-foil Cardmarket price (EUR) across all paper printings of the card.
That is the same value the game's Price clue shows. (Scryfall's own `eur>1` filter also counts
foil prices, so it is not strict enough.)

Note: the daily card is picked from this list, so rebuilding it changes which card future days
map to. Rebuild occasionally (new sets, rotation, price moves), not every day.
"""
import argparse, datetime, json, time, urllib.error, urllib.parse, urllib.request

QUERY = 'game:paper legal:standard -t:basic -is:funny -layout:reversible_card'

ap = argparse.ArgumentParser()
ap.add_argument('--min-eur', type=float, default=1.0, help='keep cards whose cheapest non-foil printing costs at least this')
args = ap.parse_args()

def get(url, tries=6):
    for attempt in range(tries):
        time.sleep(0.15)  # stay well under Scryfall's rate limit
        req = urllib.request.Request(url, headers={'User-Agent': 'mtgdle-pool-builder/1.0', 'Accept': 'application/json'})
        try:
            return json.load(urllib.request.urlopen(req))
        except urllib.error.HTTPError as e:
            if e.code not in (429, 503) or attempt == tries - 1:
                raise
            wait = int(e.headers.get('Retry-After', 0) or 0) or 15 * 2 ** attempt   # back off, honour Retry-After
            print(f'  HTTP {e.code}, waiting {wait}s…', flush=True)
            time.sleep(wait)

url = 'https://api.scryfall.com/cards/search?q=' + urllib.parse.quote(QUERY) + '&order=edhrec&unique=prints'
order, cheapest = [], {}   # order = names by first appearance (most popular first)
while url:
    page = get(url)
    for c in page['data']:
        n = c['name']
        if n not in cheapest:
            order.append(n)
            cheapest[n] = None
        eur = c.get('prices', {}).get('eur')
        if eur and float(eur) > 0:
            cheapest[n] = float(eur) if cheapest[n] is None else min(cheapest[n], float(eur))
    url = page.get('next_page')

print(f'Standard-legal cards: {len(order)}')
for t in (1, 2):
    print(f'  cheapest non-foil printing >= {t} EUR: {sum(1 for n in order if cheapest[n] is not None and cheapest[n] >= t)}')

names = [n for n in order if cheapest[n] is not None and cheapest[n] >= args.min_eur]
with open('pool.json', 'w') as f:
    json.dump({'generated': datetime.date.today().isoformat(), 'query': QUERY, 'min_eur': args.min_eur, 'names': names},
              f, ensure_ascii=False, separators=(',', ':'))
print(f'wrote pool.json with {len(names)} cards (min {args.min_eur} EUR)')
