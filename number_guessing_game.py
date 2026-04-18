import random

def number_guessing_game():
    """A number guessing game where the player guesses a number between 1 and 100."""
    
    print("=" * 45)
    print("   >> Welcome to the Number Guessing Game! <<")
    print("=" * 45)
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess it?\n")
    
    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 10  # Optional: limit attempts for challenge
    
    while True:
        try:
            guess = int(input(f"Attempt #{attempts + 1} -- Enter your guess: "))
        except ValueError:
            print("[WARNING] Please enter a valid integer!\n")
            continue
        
        if guess < 1 or guess > 100:
            print("[WARNING] Please guess a number between 1 and 100!\n")
            continue
        
        attempts += 1
        
        if guess < secret_number:
            print(f"[TOO LOW]  Try a higher number.\n")
        elif guess > secret_number:
            print(f"[TOO HIGH] Try a lower number.\n")
        else:
            print("=" * 45)
            print(f"*** Correct! The number was {secret_number}! ***")
            print(f"You guessed it in {attempts} attempt{'s' if attempts > 1 else ''}!")
            
            # Performance feedback based on attempts
            if attempts == 1:
                print("[LEGENDARY] Incredible! First try!")
            elif attempts <= 3:
                print("[EXCELLENT] Outstanding! You're a master guesser!")
            elif attempts <= 6:
                print("[GREAT JOB] Well done!")
            elif attempts <= 9:
                print("[NOT BAD]   Keep practicing!")
            else:
                print("[GOOD TRY]  You got there eventually!")
            
            print("=" * 45)
            break
    
    # Ask to play again
    play_again = input("\nWould you like to play again? (yes/no): ").strip().lower()
    if play_again in ("yes", "y"):
        print("\n" + "-" * 45)
        number_guessing_game()
    else:
        print("\nThanks for playing! Goodbye!")


if __name__ == "__main__":
    number_guessing_game()
