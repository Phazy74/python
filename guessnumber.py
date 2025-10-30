# //guess
import random

def guess_the_number_game():
    print("\n--- Welcome to Guess the Number! ---")
    print("I'm thinking of a number between 1 and 100.")

    secret_number = random.randint(1, 100)
    guesses_taken = 0

    while True:
        try:
            player_guess = int(input("Take a guess: "))
            guesses_taken += 1

            if player_guess < secret_number:
                print("Your guess is too low.")
            elif player_guess > secret_number:
                print("Your guess is too high.")
            else:
                print(f"Congratulations! You guessed the number ({secret_number}) in {guesses_taken} guesses!")
                break
        except ValueError:
            print("Invalid input. Please enter a whole number.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    print("--- Game Over ---\n")





   


guess_the_number_game()