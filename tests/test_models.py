import pytest
from pydantic import ValidationError

from app.models import Chunk, Settings


def test_chunk_model_accepts_valid_data() -> None:
    chunk = Chunk(
        id="guide/start.md#0",
        source="guide/start.md",
        position=0,
        text="Hello world",
        word_count=2,
    )

    assert chunk.model_dump() == {
        "id": "guide/start.md#0",
        "source": "guide/start.md",
        "position": 0,
        "text": "Hello world",
        "word_count": 2,
    }


def test_settings_default_values() -> None:
    settings = Settings()

    assert settings.size == 200
    assert settings.overlap == 40


def test_settings_accept_valid_values() -> None:
    settings = Settings(size=100, overlap=20)

    assert settings.size == 100
    assert settings.overlap == 20


def test_settings_reject_overlap_equal_to_size() -> None:
    with pytest.raises(ValidationError):
        Settings(size=4, overlap=4)


def test_settings_reject_overlap_greater_than_size() -> None:
    with pytest.raises(ValidationError):
        Settings(size=4, overlap=5)


def test_settings_reject_zero_size() -> None:
    with pytest.raises(ValidationError):
        Settings(size=0, overlap=0)


def test_settings_reject_negative_overlap() -> None:
    with pytest.raises(ValidationError):
        Settings(size=4, overlap=-1)
