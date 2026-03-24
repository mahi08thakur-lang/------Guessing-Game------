from game import play_game

def main():
    while True:
        play_game()

        again = input("\nPlay again? (y/n): ").lower()
        if again != 'y':
            print("👋 Thanks for playing!")
            break


if __name__ == "__main__":
    main()