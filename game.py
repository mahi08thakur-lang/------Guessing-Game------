import random
from config import LOW, HIGH, LEVELS
from utils import get_valid_number, get_level, print_message


def load_best_score():
    try:
        with open("score.txt", "r") as f:
            return int(f.read())
    except:
        return None


def save_best_score(score):
    with open("score.txt", "w") as f:
        f.write(str(score))


def play_game():
    print_message("\n🎯 Welcome to Guessing Game!")

    level = get_level()
    max_attempts = LEVELS[level]

    secret = random.randint(LOW, HIGH)
    attempts = 0

    best_score = load_best_score()

    print_message(f"\nGuess number between {LOW} and {HIGH}")
    print_message(f"Attempts allowed: {max_attempts}")

    while attempts < max_attempts:
        remaining = max_attempts - attempts
        print_message(f"\nAttempts left: {remaining}")

        guess = get_valid_number("Enter your guess: ")

        if guess < LOW or guess > HIGH:
            print_message("⚠️ Out of range!")
            continue

        attempts += 1

        if guess < secret:
            print_message("📉 Too low!")
        elif guess > secret:
            print_message("📈 Too high!")
        else:
            score = max_attempts - attempts + 1
            print_message(f"✅ Correct! Score: {score}")

            if best_score is None or score > best_score:
                print_message("🏆 New High Score!")
                save_best_score(score)

            return

    print_message(f"\n❌ Game Over! Number was {secret}")