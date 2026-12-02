from pathlib import Path

from app.models import Settings
from app.pipeline import process_documents


def test_process_documents_creates_chunks_with_ids_and_positions(
    tmp_path: Path,
) -> None:
    input_folder = tmp_path / "documents"
    input_folder.mkdir()

    document = input_folder / "sample.md"
    document.write_text("a b c d e", encoding="utf-8")

    settings = Settings(size=4, overlap=1)

    chunks = process_documents(input_folder, settings)

    assert len(chunks) == 2

    assert chunks[0].model_dump() == {
        "id": "sample.md#0",
        "source": "sample.md",
        "position": 0,
        "text": "a b c d",
        "word_count": 4,
    }

    assert chunks[1].model_dump() == {
        "id": "sample.md#1",
        "source": "sample.md",
        "position": 1,
        "text": "d e",
        "word_count": 2,
    }


def test_process_documents_uses_relative_paths(
    tmp_path: Path,
) -> None:
    input_folder = tmp_path / "documents"
    nested_folder = input_folder / "tutorial"
    nested_folder.mkdir(parents=True)

    document = nested_folder / "start.md"
    document.write_text("hello world", encoding="utf-8")

    chunks = process_documents(input_folder, Settings(size=10, overlap=2))

    assert chunks[0].source == "tutorial/start.md"
    assert chunks[0].id == "tutorial/start.md#0"


def test_process_documents_skips_empty_documents(
    tmp_path: Path,
) -> None:
    input_folder = tmp_path / "documents"
    input_folder.mkdir()

    document = input_folder / "empty.txt"
    document.write_text("   \n  \n", encoding="utf-8")

    chunks = process_documents(input_folder, Settings())

    assert chunks == []
