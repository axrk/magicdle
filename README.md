# Mtgdle

A Wordle-style guessing game for Magic: The Gathering cards. Guess cards by name; each guess is compared to the mystery card until you find it.

- **Unlimited play.** A new random card starts after each win or give-up.
- **Standard only.** The card list is every paper card legal in Standard (Scryfall's `legal:standard`), basic lands excluded.
- **Popularity-weighted answers.** Answers are drawn from that list with a bias toward the most popular cards (EDHREC rank). Autocomplete searches the same list.
- **Clues:** colors, mana value, type, rarity, expansion, price, keywords. Expansion is compared by set and release date (green = same set, yellow = same year). Price is the cheapest non-foil Cardmarket price and is green within 10%, yellow within 50%. Power/toughness columns appear once you guess a creature and the answer is a creature too.
- **First printing:** expansion and rarity come from each card's earliest paper printing.
- **Stats:** wins, average guesses, streak and best streak, stored in the browser. "Give up" reveals the card and resets the streak.

## Run locally

It is a single static page with no build step.

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Deploy

Host `index.html` on any static host, for example GitHub Pages. Card data and images come from the [Scryfall API](https://scryfall.com/docs/api), called straight from the player's browser. The page caches pool pages in `localStorage` and debounces autocomplete to keep request rates modest.

Card data and images are from Scryfall. Not affiliated with Wizards of the Coast.
