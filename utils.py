def get_valid_number(prompt):
    while True:
        try:
            num = int(input(prompt))
            return num
        except ValueError:
            print("❌ Please enter a valid number.")


def get_level():
    while True:
        level = input("Choose difficulty (easy/medium/hard): ").lower()
        if level in ["easy", "medium", "hard"]:
            return level
        print("❌ Invalid choice. Try again.")


def print_message(msg):
    print(msg)