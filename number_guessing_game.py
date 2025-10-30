# ------------------------------------------------------------
# Number Guessing Game
# Description:
#   User has to guess the number randomly chosen by the computer.
# Author: Abhishek Rana
# ------------------------------------------------------------

import random

def number_guessing_game():
    number = random.randint(1, 50)
    attempts = 0

    while True:
        guess = int(input("Guess a number between 1 and 50: "))
        attempts += 1

        if guess < number:
            print("Too low! Try again.")
        elif guess > number:
            print("Too high! Try again.")
        else:
            print(f"🎉 Correct! You guessed it in {attempts} attempts.")
            break

if __name__ == "__main__":
    number_guessing_game()
