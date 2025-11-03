import random

def makeSecret():
    """Generate and return a random secret number between 1 and 100."""
    return random.randint(1, 100)

def readGuess():
    """
    Read and validate user input.
    Returns a valid guess (1-100) or None if invalid.
    """
    user_input = input("Enter your guess (1-100): ").strip()
    
    # Check if input is blank
    if not user_input:
        print("Please enter a number!\n")
        return None
    
    # Check if input is a valid number
    try:
        guess = int(user_input)
    except ValueError:
        print("That's not a valid number. Please try again!\n")
        return None
    
    # Check if number is in valid range
    if guess < 1 or guess > 100:
        print("Please guess a number between 1 and 100!\n")
        return None
    
    return guess

def checkGuess(guess, secret):
    """
    Compare the guess to the secret number.
    Returns: 'correct', 'higher', or 'lower'
    """
    if guess == secret:
        return 'correct'
    elif guess < secret:
        return 'higher'
    else:
        return 'lower'

def playRound():
    """
    Play one complete round of the guessing game.
    Returns True if player wants to play again, False otherwise.
    """
    secret = makeSecret()
    max_tries = 7
    tries_used = 0
    
    print("\n" + "="*50)
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {max_tries} tries to guess it!")
    print("="*50 + "\n")
    
    while tries_used < max_tries:
        guess = readGuess()
        
        # If guess is invalid (None), don't count it as a try
        if guess is None:
            continue
        
        # Valid guess - increment tries
        tries_used += 1
        
        # Check the guess
        result = checkGuess(guess, secret)
        
        if result == 'correct':
            print(f"\n🎉 Correct! The secret was {secret}. You won in {tries_used} tries! 🎉\n")
            break
        else:
            remaining = max_tries - tries_used
            if remaining > 0:
                hint = "Try higher!" if result == 'higher' else "Try lower!"
                print(f"{hint} You have {remaining} tries remaining.\n")
            else:
                print(f"\nOut of tries. The secret was {secret}. Good game - play again!\n")
    
    # Ask if player wants to play again
    replay = input("Want another round? Type y to play again, anything else to exit: ").strip().lower()
    return replay == 'y'

def main():
    """Main game loop."""
    playing = True
    while playing:
        playing = playRound()
    
    print("\nThanks for playing! Goodbye! 👋\n")

if __name__ == "__main__":
    main()

