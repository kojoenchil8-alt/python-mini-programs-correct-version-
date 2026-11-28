import random
import string
import time


def play_rock_paper_scissors():
    """Play Rock, Paper, Scissors against the computer."""
    options = ("rock", "paper", "scissors")
    running = True

    print("\n--- Rock, Paper, Scissors ---")
    while running:
        player = None
        computer = random.choice(options)

        while player not in options:
            player = input("Enter a choice (rock, paper, scissors): ").strip().lower()

        print(f"Player: {player}")
        print(f"Computer: {computer}")

        if player == computer:
            print("It's a tie!")
        elif player == "rock" and computer == "scissors":
            print("You win!")
        elif player == "paper" and computer == "rock":
            print("You win!")
        elif player == "scissors" and computer == "paper":
            print("You win!")
        else:
            print("You lose!")

        if input("Play again? (y/n): ").strip().lower() != "y":
            running = False

    print("Thanks for playing!")


def generate_password(min_length, numbers=True, special_characters=True):
    """Generate a random password meeting the chosen criteria."""
    letters = string.ascii_letters
    digits = string.digits
    specials = string.punctuation

    characters = letters
    if numbers:
        characters += digits
    if special_characters:
        characters += specials

    pwd = ""
    has_number = False
    has_special = False

    while len(pwd) < min_length:
        new_char = random.choice(characters)
        pwd += new_char

        if new_char in digits:
            has_number = True
        elif new_char in specials:
            has_special = True

    while (numbers and not has_number) or (special_characters and not has_special):
        missing_number = numbers and not has_number
        missing_special = special_characters and not has_special

        if missing_number:
            pwd += random.choice(digits)
            has_number = True
        if missing_special:
            pwd += random.choice(specials)
            has_special = True

    return pwd


def run_password_generator():
    """Prompt the user for password options and display the result."""
    print("\n--- Random Password Generator ---")
    while True:
        length_input = input("Enter the minimum length of the password: ").strip()
        if length_input.isdigit() and int(length_input) > 0:
            min_length = int(length_input)
            break
        print("Please enter a valid positive number.")

    has_number = input("Should the password contain numbers? (y/n): ").strip().lower() == "y"
    has_special = input("Should the password contain special characters? (y/n): ").strip().lower() == "y"
    pwd = generate_password(min_length, has_number, has_special)
    print("The generated password is:", pwd)


def play_number_guess():
    """Play a console number guessing game from 1 to 20."""
    secret_number = random.randint(1, 20)
    attempts = 0

    print("\n--- Number Guessing Game ---")
    print("I'm thinking of a number between 1 and 20.")

    while True:
        guess_input = input("\nEnter your guess (or 'q' to quit): ").strip().lower()

        if guess_input == "q":
            print(f"Game ended! The number was {secret_number}.")
            break

        if not guess_input.isdigit():
            print("Please enter a valid number between 1 and 20.")
            continue

        guess = int(guess_input)
        attempts += 1

        if guess < 1 or guess > 20:
            print("Out of range! Pick a number from 1 to 20.")
        elif guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Correct! You guessed {secret_number} in {attempts} tries.")
            break


def create_enemy(level):
    """Generate a random enemy scaled to the player's current floor level."""
    enemies = [
        {"name": "Goblin Scout", "hp": 25 + (level * 5), "atk": 6 + level, "gold": 12},
        {"name": "Shadow Slime", "hp": 30 + (level * 6), "atk": 5 + level, "gold": 15},
        {"name": "Skeleton Knight", "hp": 40 + (level * 8), "atk": 8 + level, "gold": 22},
        {"name": "Stone Golem", "hp": 55 + (level * 10), "atk": 10 + level, "gold": 30},
    ]
    return random.choice(enemies).copy()


def battle_enemy(player, enemy):
    """Handle the battle between the player and the enemy."""
    print(f"\nA wild {enemy['name']} appears!")
    time.sleep(1)

    while enemy["hp"] > 0 and player["hp"] > 0:
        print(f"\nYour HP: {player['hp']} | Enemy HP: {enemy['hp']}")
        action = input("Choose your action (attack/run/defend): ").strip().lower()

        if action == "attack":
            damage = random.randint(max(1, player["atk"] - 2), player["atk"] + 2)
            enemy["hp"] -= damage
            print(f"You attack the {enemy['name']} for {damage} damage!")

            if enemy["hp"] <= 0:
                print(f"You defeated the {enemy['name']}!")
                player["gold"] += enemy["gold"]
                print(f"You found {enemy['gold']} gold! Total gold: {player['gold']}")
                return True

            enemy_damage = random.randint(max(1, enemy["atk"] - 2), enemy["atk"] + 2)
            player["hp"] -= enemy_damage
            print(f"The {enemy['name']} attacks you for {enemy_damage} damage!")

        elif action == "defend":
            enemy_damage = random.randint(max(1, enemy["atk"] - 2), enemy["atk"] + 2)
            enemy_damage = max(0, enemy_damage - player.get("defense", 0))
            player["hp"] -= enemy_damage
            print(f"You defend and take {enemy_damage} damage!")

        elif action == "run":
            print("You run away safely!")
            return False

        else:
            print("Invalid action. Please choose 'attack', 'run', or 'defend'.")

        time.sleep(0.5)

    if player["hp"] <= 0:
        print("You have been defeated!")

    return False


def play_dungeon_battle():
    """Run the full 5-floor dungeon battle game."""
    player = {
        "hp": 60,
        "max_hp": 60,
        "atk": 10,
        "gold": 20,
        "potions": 2,
        "floor": 1,
    }
    print("\n=== Mini Dungeon Survival ===")
    print("You have 5 floors to conquer. Defeat enemies and survive!")

    while player["floor"] <= 5 and player["hp"] > 0:
        print(f"\n--- Floor {player['floor']} ---")
        enemy = create_enemy(player["floor"])
        survived = battle_enemy(player, enemy)

        if not survived:
            break

        player["floor"] += 1
        if player["floor"] <= 5:
            print(f"You advance to floor {player['floor']}!")
            player["hp"] = min(player["max_hp"], player["hp"] + 10)
            print(f"Your HP is restored to {player['hp']}.")

    if player["hp"] > 0:
        print("\nCongratulations! You have conquered the dungeon!")


def show_how_to_use():
    """Print quick usage instructions for the mini-programs."""
    print("\n--- How to Use ---")
    print("1. Rock, Paper, Scissors: Type rock, paper, or scissors to play against the computer.")
    print("2. Random Password Generator: Choose a password length and whether to include numbers/symbols.")
    print("3. Number Guessing Game: Guess the secret number between 1 and 20 (or type 'q' to quit).")
    print("4. Mini Dungeon Survival: Fight through up to 5 floors using attack, defend, or run.")


def show_menu():
    """Display the main menu."""
    print("\nMenu:")
    print("1. Rock, Paper, Scissors")
    print("2. Random Password Generator")
    print("3. Number Guessing Game")
    print("4. Mini Dungeon Survival")
    print("5. How to Use")
    print("6. Quit")


def main():
    """Run the main menu loop."""
    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            play_rock_paper_scissors()
        elif choice == "2":
            run_password_generator()
        elif choice == "3":
            play_number_guess()
        elif choice == "4":
            play_dungeon_battle()
        elif choice == "5":
            show_how_to_use()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
