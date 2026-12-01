from assistant_core.input_utils import normalize_user_text


def test_normalize_regular_text():
    assert normalize_user_text("hello world") == "hello world"


def test_normalize_leading_and_trailing_spaces():
    assert normalize_user_text("   hello world   ") == "hello world"


def test_normalize_repeated_spaces():
    assert normalize_user_text("hello     world") == "hello world"


def test_normalize_newlines_and_tabs():
    assert normalize_user_text("hello\n\tworld") == "hello world"


def test_normalize_empty_string():
    assert normalize_user_text("") == ""


def test_normalize_whitespace_only():
    assert normalize_user_text("   \t\n   ") == ""


def test_normalize_none():
    assert normalize_user_text(None) == ""
