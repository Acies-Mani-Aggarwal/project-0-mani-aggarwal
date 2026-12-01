from app.cleaner import clean_text


def test_collapses_repeated_spaces() -> None:
    text = "Hello    world   from    Python"
    assert clean_text(text) == "Hello world from Python"


def test_removes_trailing_whitespace() -> None:
    text = "Hello world   \nPython is great   "
    assert clean_text(text) == "Hello world\nPython is great"


def test_keeps_paragraph_breaks() -> None:
    text = "First paragraph.\n\n\nSecond paragraph."
    assert clean_text(text) == "First paragraph.\n\nSecond paragraph."


def test_removes_empty_lines() -> None:
    text = "First paragraph.\n\n\n\nSecond paragraph."
    assert clean_text(text) == "First paragraph.\n\nSecond paragraph."


def test_handles_empty_text() -> None:
    assert clean_text("") == ""
