from app.chunker import chunk_words


def test_chunks_with_overlap() -> None:
    text = "a b c d e f"

    assert chunk_words(text, size=4, overlap=2) == [
        "a b c d",
        "c d e f",
    ]


def test_chunks_without_overlap() -> None:
    text = "a b c d e f"

    assert chunk_words(text, size=3, overlap=0) == [
        "a b c",
        "d e f",
    ]


def test_text_shorter_than_one_chunk() -> None:
    assert chunk_words("a b", size=4, overlap=1) == ["a b"]


def test_empty_text() -> None:
    assert chunk_words("", size=4, overlap=1) == []


def test_no_redundant_tail_chunk() -> None:
    text = "a b c d e f"

    assert chunk_words(text, size=4, overlap=2) == [
        "a b c d",
        "c d e f",
    ]
