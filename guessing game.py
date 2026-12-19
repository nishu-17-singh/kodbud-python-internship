import random

def guessing_game():
    secret = random.randint(1, 100)
    attempts = 0
    print("=== Number Guessing Game (1 to 100) ===")

    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You guessed it in {attempts} attempt(s).")
            break

if __name__ == "__main__":
    guessing_game()