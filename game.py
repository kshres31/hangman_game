MAX_WRONG_GUESSES = 6


def display_word(word, guessed_letters):
    """Return the word with unguessed letters replaced by underscores."""
    return " ".join(letter if letter in guessed_letters else "_" for letter in word)


def is_correct_guess(word, letter):
    """Check if a letter exists in the word."""
    return letter in word


def is_game_won(word, guessed_letters):
    """Check if all letters have been guessed."""
    return all(letter in guessed_letters for letter in word)


def is_game_lost(wrong_guesses):
    """Check if the player has run out of attempts."""
    return wrong_guesses >= MAX_WRONG_GUESSES


def validate_guess(guess, guessed_letters):
    """
    Validate a player's guess.

    Returns:
        (is_valid: bool, message: str)
    """
    guess = guess.strip()

    if not guess:
        return False, "Please enter a letter."

    if len(guess) > 1:
        return False, "Please enter only one letter at a time."

    if not guess.isalpha():
        return False, "Please enter a valid letter (A-Z)."

    if guess.lower() in guessed_letters:
        return False, f"You already guessed '{guess.lower()}'. Try a different letter."

    return True, ""


def process_guess(word, guess, guessed_letters, wrong_guesses):
    """
    Process a validated guess and return updated game state.

    Returns:
        (guessed_letters: set, wrong_guesses: int, message: str)
    """
    guess = guess.lower()

    if is_correct_guess(word, guess):
        guessed_letters = guessed_letters | {guess}
        return guessed_letters, wrong_guesses, f"Good guess! '{guess}' is in the word."
    else:
        guessed_letters = guessed_letters | {guess}
        wrong_guesses += 1
        return guessed_letters, wrong_guesses, f"Sorry, '{guess}' is not in the word."
