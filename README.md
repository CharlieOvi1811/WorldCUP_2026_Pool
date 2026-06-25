# ⚽ FIFA World Cup 2026 Quiniela

A personal Python console app for running a friendly World Cup prediction pool among friends. Players enter their name, predict the outcome of each match (Win / Draw / Win), and get a summary of their picks at the end.

> ⚠️ **Disclaimer:** This is a personal project for fun among friends. It is not intended for gambling or any form of wagering.

---

## Features

- Personalized welcome with player name
- Predefined match schedule for World Cup 2026 group stage fixtures
- Input validation — only accepts `1`, `X`, or `2` per match
- Clean receipt-style summary of all predictions at the end
- Easily expandable match list

---

## Prediction Key

| Input | Meaning          |
|-------|------------------|
| `1`   | Home Team Wins   |
| `X`   | Draw / Tie       |
| `2`   | Away Team Wins   |

---

## Matches Included

| Date          | Home Team       | Away Team               |
|---------------|-----------------|-------------------------|
| June 11, 2026 | 🇲🇽 Mexico        | 🇿🇦 South Africa         |
| June 11, 2026 | 🇰🇷 South Korea   | 🇨🇿 Czechia              |
| June 12, 2026 | 🇨🇦 Canada        | 🇧🇦 Bosnia & Herzegovina |
| June 12, 2026 | 🇺🇸 United States | 🇵🇾 Paraguay             |
| June 13, 2026 | 🇧🇷 Brazil        | 🇲🇦 Morocco              |
| June 14, 2026 | 🇩🇪 Germany       | 🇨🇼 Curaçao              |
| June 14, 2026 | 🇳🇱 Netherlands   | 🇯🇵 Japan                |
| June 15, 2026 | 🇦🇷 Argentina     | 🇪🇸 Spain                |

---

## How to Run

**Requirements:** Python 3.x (no external libraries needed)

```bash
python quiniela.py
```

---

## Example Session

```
==================================================
🏆 FIFA WORLD CUP 2026 QUINIELA 🏆
Entry FEE $5
==================================================

Enter your name: Charlie

Welcome Charlie!
Predict the outcome of each match.

1 = Home Team Wins
X = Draw/Tie
2 = Away Team Wins

==================================================
📅 June 11, 2026
⚽ 🇲🇽 Mexico vs 🇿🇦 South Africa
==================================================

Prediction (1 = Home, X = Draw/Tie, 2 = Away): 1

...

============================================================
🏆 CHARLIE'S QUINIELA PICKS
============================================================

🇲🇽 Mexico vs 🇿🇦 South Africa
Prediction: 🏠 Home Team Wins

...

============================================================
✅ Predictions Saved Successfully!
🍀 Good Luck!
============================================================
```

---

## How to Add or Edit Matches

Open the script and find the `matches` list. Each match is a dictionary with three fields:

```python
{
    "home": "🇧🇷 Brazil",
    "away": "🇩🇪 Germany",
    "date": "July 4, 2026"
}
```

Add, remove, or update entries in that block to customize the quiniela for any round.

---

## Code Concepts Demonstrated

| Concept | Where Used |
|---|---|
| `print()` / `input()` | Greeting, match prompts, summary output |
| List of dictionaries | `matches` — stores home, away, date per fixture |
| `for` loop | Iterates through each match |
| `while True` + `break` | Input validation loop per match |
| `.upper()` | Normalizes input so `x` and `X` both work |
| Dictionary | `predictions` — maps match name to player's pick |
| f-strings | Dynamic match display and results summary |
| `if / elif / else` | Converts `1`, `X`, `2` to readable result labels |

---

## Potential Improvements

- [ ] Support multiple players in one run and compare picks side by side
- [ ] Save predictions to a `.csv` or `.txt` file for record keeping
- [ ] Add a scoring round after matches are played to calculate who got the most right
- [ ] Load matches from an external JSON file instead of hardcoding them

---

## Author

Personal project built as a Python learning exercise and a fun World Cup activity for friends and family.
