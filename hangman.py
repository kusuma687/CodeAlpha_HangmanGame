import random

# Terminal colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Five predefined words with hints
words = {
    "apple": "A popular fruit",
    "school": "A place where students learn",
    "flower": "A colorful part of a plant",
    "python": "A programming language",
    "computer": "An electronic device"
}

levels = {
    "1": ["apple", "school"],
    "2": ["flower", "python"],
    "3": ["computer"]
}

stages = [
    """
     +---+
         |
         |
         |
        ===""",
    """
     +---+
     O   |
         |
         |
        ===""",
    """
     +---+
     O   |
     |   |
         |
        ===""",
    """
     +---+
     O   |
    /|   |
         |
        ===""",
    """
     +---+
     O   |
    /|\\  |
         |
        ===""",
    """
     +---+
     O   |
    /|\\  |
    /    |
        ===""",
    """
     +---+
     O   |
    /|\\  |
    / \\  |
        ==="""
]

wins = 0
losses = 0

def heading():
    print(CYAN + "=" * 45)
    print("       CODEALPHA - HANGMAN GAME")
    print("=" * 45 + RESET)

def instructions():
    print(YELLOW + "\nGAME INSTRUCTIONS" + RESET)
    print("1. Select a difficulty level.")
    print("2. Guess one letter at a time.")
    print("3. Use the hint to identify the word.")
    print("4. You have six incorrect guesses.")
    print("5. Repeated guesses do not reduce attempts.")
    print("6. Guess the complete word to win.")

def play_game():
    global wins, losses

    print("\nSELECT DIFFICULTY")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    while True:
        level = input("Enter choice: ").strip()

        if level in levels:
            break

        print(RED + "Invalid choice!" + RESET)

    word = random.choice(levels[level])
    guessed = []
    attempts = 6

    print(YELLOW + "\nHint: " + words[word] + RESET)

    while attempts > 0:

        print(CYAN + stages[6 - attempts] + RESET)

        display = " ".join(
            letter if letter in guessed else "_"
            for letter in word
        )

        print("\nWord:", display)
        print("Remaining attempts:", attempts)
        print("Guessed letters:", ", ".join(guessed))

        if "_" not in display:
            print(GREEN + "\nCongratulations, "
                  + player + "! You won!" + RESET)
            wins += 1
            break

        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or guess not in "abcdefghijklmnopqrstuvwxyz":
            print(RED + "Enter a single valid letter!" + RESET)
            continue

        if guess in guessed:
            print(YELLOW + "Already guessed!" + RESET)
            continue

        guessed.append(guess)

        if guess in word:
            print(GREEN + "Correct guess!" + RESET)
        else:
            attempts -= 1
            print(RED + "Wrong guess!" + RESET)

    if attempts == 0:
        print(RED + stages[6])
        print("\nGAME OVER!")
        print("Correct word:", word + RESET)
        losses += 1

    show_score()

def show_score():
    print(CYAN + "\n========== SCOREBOARD ==========")
    print("Player:", player)
    print("Games played:", wins + losses)
    print("Wins:", wins)
    print("Losses:", losses)
    print("================================" + RESET)

heading()

player = input("Enter your name: ").strip()

if not player:
    player = "Player"

print(GREEN + "\nWelcome, " + player + "!" + RESET)

while True:

    heading()

    print("1. Start Game")
    print("2. Instructions")
    print("3. View Score")
    print("4. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":

        while True:
            play_game()

            again = input(
                "\nPlay again? (yes/no): "
            ).lower().strip()

            if again not in ["yes", "y"]:
                break

    elif choice == "2":
        instructions()

    elif choice == "3":
        show_score()

    elif choice == "4":
        show_score()
        print(GREEN + "\nThanks for playing, "
              + player + "!" + RESET)
        break

    else:
        print(RED + "Invalid choice!" + RESET)
