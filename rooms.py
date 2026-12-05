import random


def is_prime(num):
    """Checks if a number is prime."""
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


def next_prime(n):
    """Finds the smallest prime number strictly greater than n."""
    candidate = n + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate


def play_room_1(player):
    """Room 1: Prime Door. Returns True if solved, False if player quits."""
    start_num = random.randint(10, 60)
    correct_answer = next_prime(start_num)

    print(f"\nROOM 1: Enter the next prime number after {start_num}.")
    while True:
        user_input = input(">> ").strip()
        if user_input.lower() == "quit":
            return False
        try:
            guess = int(user_input)
            if guess == correct_answer:
                print("Door opened!")
                return True
            else:
                player.add_penalty(10)
                print("Wrong. 10-second penalty.")
        except ValueError:
            player.add_penalty(10)
            print("Invalid input. 10-second penalty.")


def play_room_2(player):
    """Room 2: Fibonacci Lock. Returns True if solved, False if player quits."""
    # Generate a randomized starting pair so every game differs
    a = random.randint(1, 5)
    b = random.randint(a, a + 4)
    seq = [a, b]
    for _ in range(4):
        seq.append(seq[-1] + seq[-2])

    correct_answer = seq[-1] + seq[-2]
    seq_display = ", ".join(str(x) for x in seq)

    print(f"\nROOM 2: {seq_display}, ?")
    while True:
        user_input = input(">> ").strip()
        if user_input.lower() == "quit":
            return False
        try:
            guess = int(user_input)
            if guess == correct_answer:
                print("Door opened!")
                return True
            else:
                player.add_penalty(10)
                print("Wrong. 10-second penalty.")
        except ValueError:
            player.add_penalty(10)
            print("Invalid input. 10-second penalty.")


def play_room_3(player):
    """Room 3: Triangle Gate. Returns True if solved, False if player quits."""
    right_triangles = [
        (3, 4, 5),
        (5, 12, 13),
        (6, 8, 10),
        (8, 15, 17),
        (7, 24, 25),
        (9, 12, 15),
    ]
    non_right_triangles = [
        (2, 3, 4),
        (5, 5, 5),
        (4, 6, 8),
        (3, 5, 7),
        (6, 7, 9),
        (4, 5, 6),
        (7, 8, 10),
    ]

    correct_tuple = random.choice(right_triangles)
    wrong_tuples = random.sample(non_right_triangles, 2)

    options = [correct_tuple] + wrong_tuples
    random.shuffle(options)

    labels = ["A", "B", "C"]
    option_map = dict(zip(labels, options))
    correct_label = [lbl for lbl, sides in option_map.items() if sides == correct_tuple][0]

    print("\nROOM 3: Which is a right-angled triangle?")
    print(f"A. {option_map['A']}   B. {option_map['B']}   C. {option_map['C']}")

    while True:
        user_input = input(">> ").strip().upper()
        if user_input == "QUIT":
            return False
        if user_input in labels:
            if user_input == correct_label:
                print("Door opened!")
                return True
            else:
                player.add_penalty(10)
                print("Wrong. 10-second penalty.")
        else:
            player.add_penalty(10)
            print("Invalid option. Enter A, B, or C. 10-second penalty.")


def generate_clue_file(clue_filename="clue.txt"):
    """Creates a randomized clue file where exactly one word appears 3 times."""
    word_pool = [
        "key", "door", "lamp", "vault", "lock", "code", "gem", "map", "torch", "coin"
    ]
    chosen_words = random.sample(word_pool, 4)
    target_word = chosen_words[0]  # Appears 3 times
    two_time_word = chosen_words[1]  # Appears 2 times
    one_time_words = chosen_words[2:]  # Appear 1 time each

    words_list = [target_word] * 3 + [two_time_word] * 2 + one_time_words
    random.shuffle(words_list)

    with open(clue_filename, "w", encoding="utf-8") as f:
        f.write(" ".join(words_list))


def play_room_4(player, clue_filename="clue.txt"):
    """Room 4: Secret File. Reads clue.txt and checks which word appears 3 times."""
    generate_clue_file(clue_filename)

    try:
        with open(clue_filename, "r", encoding="utf-8") as f:
            content = f.read().strip()
    except FileNotFoundError:
        print(f"Error: Clue file '{clue_filename}' is missing.")
        return False

    words = content.lower().split()
    counts = {}
    for w in words:
        counts[w] = counts.get(w, 0) + 1

    target_word = [w for w, c in counts.items() if c == 3][0]

    print(f"\nROOM 4: The file ({clue_filename}) contains: {content}")
    print("Which word appears exactly three times?")

    while True:
        user_input = input(">> ").strip().lower()
        if user_input == "quit":
            return False
        if user_input == target_word:
            print("Door opened!")
            return True
        else:
            player.add_penalty(10)
            print("Wrong. 10-second penalty.")