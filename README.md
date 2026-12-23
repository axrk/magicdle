# Mtgdle

A Wordle-style guessing game for Magic: The Gathering cards. Guess cards by name; each guess is compared to the mystery card until you find it.

- **Unlimited play.** A new random card starts after each win or give-up.
- **Modern, over €1.** Answers and suggestions are limited to cards legal in the Modern format with a Cardmarket price above €1. Scryfall's `eur>1` also counts foil prices, so each answer is re-checked and only kept if a non-foil printing is above €1. Autocomplete suggestions use the looser `eur>1` filter.
- **Popularity-weighted answers.** Cards are drawn from all Modern-legal cards, weighted by EDHREC rank, with a 10% chance of a fully random card.
- **Clues:** colors, mana value, type, rarity, first-print year, keywords. Power/toughness columns appear once you guess a creature and the answer is a creature too.
- **First printing:** year and rarity come from each card's earliest paper printing.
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
