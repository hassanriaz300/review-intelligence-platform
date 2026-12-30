from review_intelligence.preprocessing.text_cleaner import (
    normalize_whitespace,
    normalize_unicode,
    clean_text,
)


def test_leading_trailing_spaces():
    assert normalize_whitespace("  Hello  ") == "Hello"


def test_multiple_spaces():
    assert normalize_whitespace("Very   good book") == "Very good book"


def test_newlines():
    assert normalize_whitespace("Hello\nWorld") == "Hello World"


def test_tabs():
    assert normalize_whitespace("Hello\tWorld") == "Hello World"


def test_empty_string():
    assert normalize_whitespace("") == ""


def test_whitespace_only():
    assert normalize_whitespace("   \n\t  ") == ""


def test_unicode_normalization():
    assert normalize_unicode("cafe\u0301") == "caf\u00e9"


def test_clean_text():
    assert clean_text("  I loved   the cafe\u0301. \n") == "I loved the café."


def test_preserve_punctuation():
    assert clean_text("  Amazing!!!  ") == "Amazing!!!"


def test_preserve_negation():
    assert clean_text("I did   NOT like it.") == "I did NOT like it."


def test_preserve_emoji():
    assert clean_text("  Great book 😊  ") == "Great book 😊"


def test_clean_text_idempotency():
    text = "  Very   good book. "
    cleaned = clean_text(text)

    assert clean_text(cleaned) == cleaned
