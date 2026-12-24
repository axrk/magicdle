# Magicdle

A daily Magic: The Gathering card guessing game, in the spirit of Wordle. Live at https://axrk.github.io/magicdle/

## Games

- **Classic**: guess the card by name. Each guess is compared column by column: colors, mana value, type, rarity, expansion, price and keywords (power/toughness appear once both cards are creatures). Guesses are unlimited.
- **Artwork**: recognise the card from its artwork, blurred at first. Each wrong guess clears it by one of 20 levels. Guesses stay unlimited and the card is only revealed when found or given up. Answers come from the 300 most popular cards in the list.

Each game has two formats:

- **Daily**: one card per day for everyone, with stats (wins, average guesses, streak). The day changes at midnight, Paris time.
- **Practice**: unlimited rounds, no stats. Each game keeps its round in progress.

## The card list

Standard-legal paper cards (basic lands excluded) whose cheapest non-foil Cardmarket price is at least €1, ranked by EDHREC popularity. Daily cards are drawn with a popularity bias. Expansion and rarity use each card's earliest paper printing. Price is the cheapest non-foil Cardmarket price across all paper printings.

To rebuild the list (this changes which card future days map to):

```bash
python3 scripts/build-pool.py --min-eur 1
```

The daily card is computed in the browser from the date, so there is no backend. Card data and images come from [Scryfall](https://scryfall.com).

Unofficial, and not affiliated with Wizards of the Coast.
