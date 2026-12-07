import random

print("Welcome to Rock, Paper, and Scissors! First to 3 Wins.")

options = {
    "r": "🪨", 
    "s": "✂️", 
    "p": "📄"
    }

user_wins = 0
comp_wins = 0

while True:
    while True:
        pick = input(f"Rock, paper, or scissors? (r/p/s): ").lower().strip()
        comp_choice = random.choice(list(options.values()))
        if pick in options:
            break
        print("Invalid choice!")
    
    user_choice = options[pick]

    print(f"You chose {user_choice}")
    print(f"Computer chose {comp_choice}")
    
    if comp_choice == user_choice:
        print("\nDraw!")
        print(f"\nYour score: {user_wins}")
        print(f"Compuer score: {comp_wins}")
    elif comp_choice == options["r"] and user_choice == options["p"] or comp_choice == options["p"] and user_choice == options["s"] or comp_choice == options["s"] and user_choice == options["r"]:
        user_wins += 1
        print("\nYou win!")
        print(f"\nYour score: {user_wins}")
        print(f"Compuer score: {comp_wins}")
    else:
        comp_wins += 1
        print("\nYou lose!")
        print(f"\nYour score: {user_wins}")
        print(f"Computer score: {comp_wins}")

    if user_wins == 3:
        print("You obliterated the computer!")
        break
    elif comp_wins == 3:
        print("You're so bad at this game. <33")
        break

    while True:
        yn = input("\nContinue? (y/n): ").strip().lower()
        if yn in ("y", "n"):
            break
        print("Invalid choice!")

    if yn == "n":
        print("\nThank you for playing!")
        break
    else:
        print("\nEnjoy!")
        continue