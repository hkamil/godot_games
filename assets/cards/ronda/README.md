# Ronda Card Assets

Minimal, generated card art for the Moroccan card game Ronda.

## Rules/deck source

The deck structure is based on the French Wikipedia page for Ronda:
<https://fr.wikipedia.org/wiki/Ronda_(jeu_de_cartes)>

Ronda uses a 40-card Spanish deck:

- Total cards: 40
- Suits/colors: Coins/Deniers/Oros, Cups/Coupes/Copas, Swords/Epees/Espadas, Clubs/Batons/Bastos
- Ranks: 1, 2, 3, 4, 5, 6, 7, 10, 11, 12
- Missing ranks: 8 and 9
- Face names: 10 = Jack/Valet, 11 = Knight/Cavalier, 12 = King/Roi

## Folder structure

```text
assets/
  cards/
    ronda/
      README.md
      deck_manifest.json
      coin_1.png ... coin_12.png
      cup_1.png ... cup_12.png
      sword_1.png ... sword_12.png
      club_1.png ... club_12.png
tools/
  generate_ronda_cards.py
requirements.txt
```

Only ranks 1-7 and 10-12 are generated for each suit.

## Full card list

| File | Suit | Local suit | Rank | Name |
| --- | --- | --- | --- | --- |
| `coin_1.png` | Coins | Oros | 1 | Ace |
| `coin_2.png` | Coins | Oros | 2 | Two |
| `coin_3.png` | Coins | Oros | 3 | Three |
| `coin_4.png` | Coins | Oros | 4 | Four |
| `coin_5.png` | Coins | Oros | 5 | Five |
| `coin_6.png` | Coins | Oros | 6 | Six |
| `coin_7.png` | Coins | Oros | 7 | Seven |
| `coin_10.png` | Coins | Oros | 10 | Jack |
| `coin_11.png` | Coins | Oros | 11 | Knight |
| `coin_12.png` | Coins | Oros | 12 | King |
| `cup_1.png` | Cups | Copas | 1 | Ace |
| `cup_2.png` | Cups | Copas | 2 | Two |
| `cup_3.png` | Cups | Copas | 3 | Three |
| `cup_4.png` | Cups | Copas | 4 | Four |
| `cup_5.png` | Cups | Copas | 5 | Five |
| `cup_6.png` | Cups | Copas | 6 | Six |
| `cup_7.png` | Cups | Copas | 7 | Seven |
| `cup_10.png` | Cups | Copas | 10 | Jack |
| `cup_11.png` | Cups | Copas | 11 | Knight |
| `cup_12.png` | Cups | Copas | 12 | King |
| `sword_1.png` | Swords | Espadas | 1 | Ace |
| `sword_2.png` | Swords | Espadas | 2 | Two |
| `sword_3.png` | Swords | Espadas | 3 | Three |
| `sword_4.png` | Swords | Espadas | 4 | Four |
| `sword_5.png` | Swords | Espadas | 5 | Five |
| `sword_6.png` | Swords | Espadas | 6 | Six |
| `sword_7.png` | Swords | Espadas | 7 | Seven |
| `sword_10.png` | Swords | Espadas | 10 | Jack |
| `sword_11.png` | Swords | Espadas | 11 | Knight |
| `sword_12.png` | Swords | Espadas | 12 | King |
| `club_1.png` | Clubs | Bastos | 1 | Ace |
| `club_2.png` | Clubs | Bastos | 2 | Two |
| `club_3.png` | Clubs | Bastos | 3 | Three |
| `club_4.png` | Clubs | Bastos | 4 | Four |
| `club_5.png` | Clubs | Bastos | 5 | Five |
| `club_6.png` | Clubs | Bastos | 6 | Six |
| `club_7.png` | Clubs | Bastos | 7 | Seven |
| `club_10.png` | Clubs | Bastos | 10 | Jack |
| `club_11.png` | Clubs | Bastos | 11 | Knight |
| `club_12.png` | Clubs | Bastos | 12 | King |

## Regenerating the PNGs

Install dependencies, then run:

```sh
python3 -m pip install -r requirements.txt
python3 tools/generate_ronda_cards.py
```

The script creates transparent PNG cards at 320x480 pixels, optimized for small file size and mobile UI use. It also writes `deck_manifest.json` for loading card metadata in game code.
