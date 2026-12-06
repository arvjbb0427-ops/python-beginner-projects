import random
print("Welcome to Guess The Number game!")
score = 0
attempts = 5

while True:
    try:
        numr = int(input("Enter your desired range: "))
        if numr < 10:
            print("Too low! Please enter a higher range.")
        else:
            print("Game start!")
            break
    except ValueError:
        print("Please enter an appropriate value.")

num = random.randint(1, numr)

while True:
    try:
        numg = int(input(f"Guess the number between 1 to {numr}: "))

        if numg > numr:
            print("Can't enter number that exceeds range!")
            continue
        
        if numg == num:
            print("\nCongratulations! You guessed the number.")
            score += 1
            attempts = 5
            print(f"Your score: {score}")
            while True:
                choice = input("Want to play again? (y/n): ").lower()
                if choice in ("y", "n"):
                    break
                print("\nInvalid choice. Please choose between ('y' or 'n'): ")
            
            if choice == "y":
                print("\nHave fun!")
                num = random.randint(1, numr)
                continue
            else:
                print("\nThanks for playing!")
                print(f"Your total score is {score}.")
                break
        elif numg > num:
            print("Too high!")
        else:
            print("Too low!")

        attempts -= 1
        print(f"\nYou have {attempts} remaining.")

        if attempts == 0:
            print("\nYou lost!")
            print(f"The right answer is {num}!")

            while True:
                choice = input("Want to play again? (y/n): ").lower()
                if choice in ("y", "n"):
                    break
                print("\nInvalid choice. Please choose between ('y' or 'n'): ")

            if choice == "y":
                print("\nHave fun!")
                num = random.randint(1, numr)
                attempts = 5
                continue
            else:
                print("\nThanks for playing!")
                print(f"Your total score is {score}.")
                break
    except ValueError:
        print("Please enter a valid number.")