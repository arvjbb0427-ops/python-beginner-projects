import random

print("Welcome to Dice Rolling Game!")

rolls = 0
while True:
    roll = input("Roll the dice? (y/n): ").lower()
    if roll == "y":
        try:
            choice = int(input("How many dice you want to roll?: "))
            if choice <= 0:
                print("Please enter a number greater than zero!")
                continue

            results = []
            for i in range(1, choice + 1):
                results.append(random.randint(1, 6))
                rolls += 1

            print(f"You rolled a {tuple(results)}!")
            print(f"You've rolled a total of {rolls} times!")
        except ValueError:
            print("Please enter a valid value!")
    elif roll == "n":
        print("Thanks for playing!")
        break
    else:
        print("Invalid Choice!")