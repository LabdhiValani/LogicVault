import json
import os
import time
from datetime import datetime
from rooms import play_room_1, play_room_2, play_room_3, play_room_4


class Player:
    """Represents a LogicVault player with name, penalties, and escape time."""

    def __init__(self, name):
        self.name = name.strip()
        self.penalties = 0
        self.escape_time = 0

    def add_penalty(self, seconds=10):
        self.penalties += seconds

    def set_escape_time(self, raw_seconds):
        self.escape_time = round(raw_seconds) + self.penalties


LEADERBOARD_FILE = "leaderboard.json"
CLUE_FILE = "clue.txt"


def load_leaderboard():
    """Loads leaderboard entries from file; returns empty list if missing or invalid."""
    if not os.path.exists(LEADERBOARD_FILE):
        return []
    try:
        with open(LEADERBOARD_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_score(player):
    """Saves the player's escape time and current date, keeping the top 5 fastest."""
    records = load_leaderboard()
    records.append(
        {
            "name": player.name,
            "escape_time": player.escape_time,
            "penalties": player.penalties,
            "date": datetime.now().strftime("%d-%m-%Y"),
        }
    )
    records.sort(key=lambda r: r["escape_time"])
    top_five = records[:5]

    with open(LEADERBOARD_FILE, "w", encoding="utf-8") as f:
        json.dump(top_five, f, indent=4)


def view_leaderboard():
    """Displays the top 5 fastest players with their dates."""
    records = load_leaderboard()
    print("\n===== TOP 5 LEADERBOARD =====")
    if not records:
        print("No escapes recorded yet. Be the first to escape!")
        return

    print(f"{'Rank':<6} {'Player':<18} {'Escape Time':<14} {'Date'}")
    print("-" * 52)
    for rank, rec in enumerate(records[:5], start=1):
        print(
            f"{rank:<6} {rec['name']:<18} {str(rec['escape_time']) + ' s':<14} {rec['date']}"
        )


def start_game():
    """Runs the 4-room escape sequence and records escape time on completion."""
    while True:
        name = input("\nEnter your name:\n>> ").strip()
        if name.lower() == "quit":
            print("Game aborted.")
            return
        if name:
            break
        print("Name cannot be empty.")

    player = Player(name)
    print("\nTimer started! Solve all 4 rooms to escape (type 'quit' anytime to abort).")
    start_time = time.time()

    room_functions = [
        lambda p: play_room_1(p),
        lambda p: play_room_2(p),
        lambda p: play_room_3(p),
        lambda p: play_room_4(p, CLUE_FILE),
    ]

    for room_fn in room_functions:
        escaped_room = room_fn(player)
        if not escaped_room:
            print("You quit the vault. Score not saved.")
            return

    raw_time = round(time.time() - start_time)
    player.set_escape_time(raw_time)

    print("\nYou escaped!")
    print(f"Time: {raw_time} s   Penalty: {player.penalties} s   Escape time: {player.escape_time} s")
    save_score(player)


def display_menu():
    print("\n===== LOGICVAULT =====")
    print("1. Start game")
    print("2. View leaderboard")
    print("3. Exit")


def main():
    while True:
        display_menu()
        try:
            choice = int(input(">> "))
        except ValueError:
            print("Invalid choice. Please enter 1, 2, or 3.")
            continue

        if choice == 1:
            start_game()
        elif choice == 2:
            view_leaderboard()
        elif choice == 3:
            print("Goodbye! Thanks for playing LogicVault.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()