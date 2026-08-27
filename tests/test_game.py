from game import (
    display_word,
    is_correct_guess,
    is_game_won,
    is_game_lost,
    validate_guess,
    process_guess,
    MAX_WRONG_GUESSES,
)
from words import choose_word, get_categories, CATEGORIES


# --- display_word tests ---

def test_display_word_no_guesses():
    assert display_word("hello", set()) == "_ _ _ _ _"


def test_display_word_all_guesses():
    assert display_word("hello", set("hello")) == "h e l l o"


def test_display_word_partial_guesses():
    result = display_word("hello", {"h", "l"})
    assert result == "h _ l l _"


def test_display_word_single_letter():
    assert display_word("a", {"a"}) == "a"


def test_display_word_repeated_letters():
    result = display_word("banana", {"a"})
    assert result == "_ a _ a _ a"


# --- is_correct_guess tests ---

def test_correct_guess():
    assert is_correct_guess("hello", "h") is True


def test_incorrect_guess():
    assert is_correct_guess("hello", "z") is False


def test_correct_guess_middle():
    assert is_correct_guess("python", "t") is True


# --- is_game_won tests ---

def test_game_won():
    assert is_game_won("cat", {"c", "a", "t"}) is True


def test_game_not_won():
    assert is_game_won("cat", {"c", "a"}) is False


def test_game_won_with_repeats():
    assert is_game_won("banana", {"b", "a", "n"}) is True


# --- is_game_lost tests ---

def test_game_lost():
    assert is_game_lost(MAX_WRONG_GUESSES) is True


def test_game_not_lost():
    assert is_game_lost(MAX_WRONG_GUESSES - 1) is False


def test_game_lost_zero():
    assert is_game_lost(0) is False


# --- validate_guess tests ---

def test_valid_guess():
    valid, msg = validate_guess("a", set())
    assert valid is True
    assert msg == ""


def test_valid_guess_uppercase():
    valid, msg = validate_guess("A", set())
    assert valid is True


def test_empty_guess():
    valid, msg = validate_guess("", set())
    assert valid is False
    assert "letter" in msg.lower()


def test_whitespace_guess():
    valid, msg = validate_guess("   ", set())
    assert valid is False


def test_multiple_characters():
    valid, msg = validate_guess("ab", set())
    assert valid is False


def test_number_guess():
    valid, msg = validate_guess("1", set())
    assert valid is False


def test_symbol_guess():
    valid, msg = validate_guess("!", set())
    assert valid is False


def test_duplicate_guess():
    valid, msg = validate_guess("a", {"a"})
    assert valid is False
    assert "already" in msg.lower()


def test_duplicate_guess_case_insensitive():
    valid, msg = validate_guess("A", {"a"})
    assert valid is False


# --- process_guess tests ---

def test_process_correct_guess():
    guessed, wrong, msg = process_guess("hello", "h", set(), 0)
    assert "h" in guessed
    assert wrong == 0
    assert "good" in msg.lower() or "in the word" in msg.lower()


def test_process_incorrect_guess():
    guessed, wrong, msg = process_guess("hello", "z", set(), 0)
    assert "z" in guessed
    assert wrong == 1
    assert "not in the word" in msg.lower()


def test_process_guess_case_insensitive():
    guessed, wrong, msg = process_guess("hello", "H", set(), 0)
    assert "h" in guessed
    assert wrong == 0


def test_process_increments_wrong_count():
    _, wrong, _ = process_guess("hello", "x", set(), 3)
    assert wrong == 4


def test_process_correct_preserves_wrong_count():
    _, wrong, _ = process_guess("hello", "h", set(), 3)
    assert wrong == 3


# --- words module tests ---

def test_choose_word_returns_string():
    word = choose_word("fruits")
    assert isinstance(word, str)


def test_choose_word_from_category():
    word = choose_word("animals")
    assert word in CATEGORIES["animals"]


def test_choose_word_random():
    word = choose_word()
    all_words = []
    for words in CATEGORIES.values():
        all_words.extend(words)
    assert word in all_words


def test_get_categories_returns_list():
    cats = get_categories()
    assert isinstance(cats, list)
    assert len(cats) > 0


def test_all_words_lowercase():
    for category, words in CATEGORIES.items():
        for word in words:
            assert word == word.lower(), f"'{word}' in {category} is not lowercase"


def test_no_empty_words():
    for category, words in CATEGORIES.items():
        for word in words:
            assert len(word) > 0, f"Empty word in {category}"
