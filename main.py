from words import get_categories, choose_word
from hangman_art import STAGES, WIN_LOGO, LOSS_LOGO
from game import (
    display_word,
    is_game_won,
    is_game_lost,
    validate_guess,
    process_guess,
    MAX_WRONG_GUESSES,
)


def choose_category():
    """Let the player pick a category, or choose random."""
    categories = get_categories()
    print("\nChoose a category:")
    for i, cat in enumerate(categories, 1):
        print(f"  {i}. {cat.title()}")
    print(f"  {len(categories) + 1}. Random")

    while True:
        choice = input(f"\nEnter your choice (1-{len(categories) + 1}): ").strip()
        if choice.isdigit():
            num = int(choice)
            if 1 <= num <= len(categories):
                return categories[num - 1]
            if num == len(categories) + 1:
                return None
        print("Invalid choice. Please enter a number from the list.")


def get_player_guess(guessed_letters):
    """Get and validate a guess from the player."""
    while True:
        guess = input("\nGuess a letter: ").strip()
        valid, message = validate_guess(guess, guessed_letters)
        if valid:
            return guess
        print(message)


def show_game_state(word, guessed_letters, wrong_guesses):
    """Display the current game state."""
    print(f"\nWord: {display_word(word, guessed_letters)}")
    sorted_guesses = sorted(guessed_letters)
    print(f"Guessed letters: {', '.join(sorted_guesses) if sorted_guesses else '-'}")
    print(f"Attempts remaining: {MAX_WRONG_GUESSES - wrong_guesses}")
    print(STAGES[wrong_guesses])


def play_round():
    """Play a single round of hangman."""
    category = choose_category()
    word = choose_word(category)
    guessed_letters = set()
    wrong_guesses = 0

    print(f"\n--- Category: {category.title() if category else 'Random'} ---")
    print(f"The word has {len(word)} letters.")

    while not is_game_won(word, guessed_letters) and not is_game_lost(wrong_guesses):
        show_game_state(word, guessed_letters, wrong_guesses)
        guess = get_player_guess(guessed_letters)
        guessed_letters, wrong_guesses, message = process_guess(
            word, guess, guessed_letters, wrong_guesses
        )
        print(f"\n{message}")

    # Final display
    show_game_state(word, guessed_letters, wrong_guesses)

    if is_game_won(word, guessed_letters):
        print(WIN_LOGO)
        print(f"The word was: {word}")
        print("Great job!")
    else:
        print(LOSS_LOGO)
        print(f"The word was: {word}")
        print("Better luck next time!")


def main():
    """Main entry point for the hangman game."""
    print("=" * 32)
    print("        HANGMAN GAME")
    print("=" * 32)
    print("\nWelcome to Hangman!")

    while True:
        play_round()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            break

    print("\nThanks for playing Hangman!")


if __name__ == "__main__":
    main()
