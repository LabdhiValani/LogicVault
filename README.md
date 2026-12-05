# LogicVault: A Text-Based Challenge System Using Python

A timed, menu-driven Python escape room game where players solve four randomized logic puzzles to unlock four doors, incur 10-second time penalties for incorrect answers, and compete for a spot on the Top 5 leaderboard.

## Game Rooms & Concepts
1. **Room 1 — Prime Door:** Prompts for the next prime number after a randomly generated integer using loops and prime-checking conditions.
2. **Room 2 — Fibonacci Lock:** Generates a randomized Fibonacci sequence and asks for the next term in the series.
3. **Room 3 — Triangle Gate:** Presents three side-length tuples (`A`, `B`, `C`) in randomized order and challenges the player to identify the single right-angled triangle ($a^2 + b^2 = c^2$).
4. **Room 4 — Secret File:** Writes a randomized set of clue words to `clue.txt` and challenges the player to identify the single word appearing **exactly three times** using file handling and dictionaries.

## Key Features
- **Timer & Penalty System:** Tracks real-time escape duration (`time` module), adds 10-second penalties per wrong or invalid input, and allows typing `quit` at any time without saving a score.
- **Top 5 Leaderboard:** Stores player names, escape times, and completion dates (`datetime` module) in `leaderboard.json` and displays the five fastest runs.
- **Modular Architecture:** Separates room puzzle logic (`rooms.py`) from the `Player` class, timer, and leaderboard menu (`main.py`).

## Files Included
- `main.py` — Main menu, `Player` class, escape timer, and leaderboard persistence.
- `rooms.py` — User-defined module containing puzzle generators and logic for all four rooms.
- `clue.txt` — Clue file generated and read during Room 4.
- `leaderboard.json` — Saved Top 5 fastest escape records.
