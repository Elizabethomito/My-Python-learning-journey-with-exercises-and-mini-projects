import random

while True:
    print("\nWelcome to the Number Guessing Game!")

    difficulty = input("Choose difficulty (easy / medium / hard): ").lower()

    if difficulty == "easy":
        max_attempts = 10
    elif difficulty == "medium":
        max_attempts = 5
    else:
        max_attempts = 3

    secret_number = random.randint(1, 20)
    wrong_guesses = 0

    print("I am thinking of a number between 1 and 20.")

    for attempt in range(1, max_attempts + 1):
        guess = int(input(f"Attempt {attempt}/{max_attempts}: Take a guess: "))

        if guess < secret_number:
            print("Too low!")
            wrong_guesses += 1
        elif guess > secret_number:
            print("Too high!")
            wrong_guesses += 1
        else:
            print(f"🎉 Correct! You guessed it in {attempt} attempts.")
            print("Wrong guesses:", wrong_guesses)
            break
    else:
        print(f"😢 You lost! The number was {secret_number}.")
        print("Wrong guesses:", wrong_guesses)

    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again != "yes":
        print("Thanks for playing! 👋")
        break
