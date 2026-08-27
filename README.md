# Hangman Game

A terminal-based Hangman game written in Python. Pick a category, guess letters, and try to figure out the secret word before the hangman is fully drawn!

## Features

- **Category selection** — Choose from Fruits, Animals, Countries, Colors, Sports, or let it be random
- **ASCII hangman art** — Visual hangman progression as you make wrong guesses
- **Input validation** — Handles empty input, numbers, symbols, and multi-character guesses
- **Duplicate guess detection** — Won't penalize you for guessing the same letter twice
- **Case-insensitive** — `A` and `a` are treated the same
- **Replay support** — Play multiple rounds without restarting
- **Win/loss detection** — Clear end-game messages with word reveal

## How to Run

```bash
python main.py
```

## How to Play

1. Run the game
2. Choose a category (or pick Random)
3. Guess one letter at a time
4. Correct guesses reveal the letter in the word
5. Wrong guesses add to the hangman drawing
6. You have 6 incorrect guesses before it's game over
7. Guess the full word to win!

## Example Gameplay

```
================================
        HANGMAN GAME
================================

Welcome to Hangman!

Choose a category:
  1. fruits
  2. animals
  3. countries
  4. colors
  5. sports
  6. Random

Enter your choice (1-6): 2

--- Category: Animals ---
The word has 5 letters.

Word: _ _ _ _ _
Guessed letters: -
Attempts remaining: 6

  +---+
  |   |
      |
      |
      |
      |
=========

Guess a letter: e

Sorry, 'e' is not in the word.

Word: _ _ _ _ _
Guessed letters: e
Attempts remaining: 5

Guess a letter: t

Good guess! 't' is in the word.

Word: _ _ _ _ t
Guessed letters: e, t
Attempts remaining: 5
```

## Technologies

- Python 3
- Python standard library (`random`)
- pytest (for testing)

## How to Test

```bash
python -m pytest tests/ -v
```

## Project Structure

```
hangman-game/
├── main.py           # Entry point and game loop
├── game.py           # Core game logic (testable)
├── words.py          # Word lists organized by category
├── hangman_art.py    # ASCII art for hangman stages
├── tests/
│   └── test_game.py  # Unit tests
├── README.md
└── .gitignore
```

## What I Learned

- Functions and modular code organization
- Loops and conditional logic
- String manipulation and list comprehensions
- Sets for tracking guessed letters
- Random selection with `random.choice()`
- Input validation and error handling
- Separating game logic from user interface for testability
- Writing unit tests with pytest
