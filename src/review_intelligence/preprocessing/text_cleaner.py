import unicodedata


def normalize_whitespace(text: str) -> str:
    """Normalize whitespace in review text."""

    return " ".join(text.split())


def normalize_unicode(text: str) -> str:
    """Normalize Unicode characters using NFC."""

    return unicodedata.normalize("NFC", text)


def clean_text(text: str) -> str:
    """Unicode and whitespace normalization."""

    text = normalize_unicode(text)
    text = normalize_whitespace(text)

    return text
