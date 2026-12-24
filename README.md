# Magicdle

A Wordle-style guessing game for Magic: The Gathering cards. Guess cards by name; each guess is compared to the mystery card until you find it.

- **Two games, each daily or practice.** Pick **Clues** or **Art**, then **Daily** or **Practice**, for four modes in all.
- **Daily card (Clues).** One mystery card per day, the same for everyone. It changes at 00:00 UTC. Progress is saved in the browser, and you can copy an emoji result grid.
- **Art mode.** A separate daily card from the 300 most popular cards in the list, shown only as its artwork, blurred. There are 20 blur levels, from 100% down to 0%, and each wrong guess clears the picture one level. Once it is fully clear you can keep guessing without limit. The card is only revealed when you find it (or give up). There is no clue grid, and guesses are checked by name. It has its own saved progress, streak and stats.
- **Practice modes.** Both Clues and Art have an unlimited Practice version with random cards. Practice rounds don't count towards stats.
- **Standard, worth at least €1.** The card list (`pool.json`) is every paper card legal in Standard (basic lands excluded) whose cheapest non-foil printing costs at least €1 on Cardmarket, most popular first. That is the same price the Price clue shows. It currently holds 670 cards (437 at €2+).
- **Popularity-weighted answers.** The daily and practice cards are drawn from that list with a bias toward the most popular cards (EDHREC rank). Autocomplete searches the same list.
- **Clues:** colors, mana value, type, rarity, expansion, price, keywords. Expansion is compared by set and release date (green = same set, yellow = same year). Price is the cheapest non-foil Cardmarket price and is green within 10%, yellow within 50%. Power/toughness columns appear once you guess a creature and the answer is a creature too.
- **First printing:** expansion and rarity come from each card's earliest paper printing.
- **Stats:** daily wins, average guesses, streak and best streak, stored in the browser. A missed day breaks the streak, and "Give up" on the daily card resets it.

## Run locally

It is a single static page with no build step.

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Deploy

Host `index.html` on any static host, for example GitHub Pages. Card data and images come from the [Scryfall API](https://scryfall.com/docs/api), called straight from the player's browser. The page caches pool pages in `localStorage` and debounces autocomplete to keep request rates modest.

Card data and images are from Scryfall. Not affiliated with Wizards of the Coast.

## Updating the card list

`pool.json` is generated, not hand-edited. Rebuild it when new sets arrive or cards rotate:

```bash
python3 scripts/build-pool.py --min-eur 1
```

The daily card is picked from this list by date, so rebuilding it changes which card future days map to. Pass `--min-eur 2` for a stricter price floor. Rebuild occasionally, not daily. The daily card is computed in the browser, so anyone reading the code could work it out in advance.
