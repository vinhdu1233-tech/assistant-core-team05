def normalize_user_text(text: str) -> str:
    """Normalize user-provided text for consistent processing.

    - Converts non-string input to a string.
    - Removes leading/trailing whitespace.
    - Collapses repeated whitespace characters.
    - Returns an empty string for blank input.
    """
    if text is None:
        return ""

    text = str(text).strip()

    if not text:
        return ""

    return " ".join(text.split())
