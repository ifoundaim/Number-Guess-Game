# Number Guessing Game

A simple terminal-based number guessing game where you try to guess a randomly generated number between 1 and 100.

## How to Play

Run the game using Python:

```bash
python number_guess_game.py
```

## Game Rules

- The computer picks a secret number between 1 and 100
- You have 7 tries to guess the correct number
- After each valid guess, you'll get a hint: "Try higher!" or "Try lower!"
- Invalid guesses (blank, non-numbers, or out of range) don't count against your tries
- Win by guessing correctly within 7 tries!

## Features

- Input validation (rejects non-numbers and out-of-range values)
- Remaining tries counter
- Replay option after each round
- Clear feedback messages

## Example Gameplay

```
Welcome to the Number Guessing Game!
I'm thinking of a number between 1 and 100.
You have 7 tries to guess it!

Enter your guess (1-100): 50
Try higher! You have 6 tries remaining.

Enter your guess (1-100): 75
Try lower! You have 5 tries remaining.

Enter your guess (1-100): 63
🎉 Correct! The secret was 63. You won in 3 tries! 🎉

Want another round? Type y to play again, anything else to exit:
```

Enjoy the game!

