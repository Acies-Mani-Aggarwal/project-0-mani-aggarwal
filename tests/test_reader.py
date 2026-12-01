from pathlib import Path

from app.reader import read_documents


def test_reads_only_text_files(tmp_path: Path) -> None:
    (tmp_path / "a.md").write_text("hello", encoding="utf-8")
    (tmp_path / "b.txt").write_text("world", encoding="utf-8")
    (tmp_path / "c.png").write_bytes(b"\x89PNG")

    documents = list(read_documents(tmp_path))

    names = sorted(path.name for path, _ in documents)

    assert names == ["a.md", "b.txt"]


def test_reads_files_in_subfolders(tmp_path: Path) -> None:
    nested_folder = tmp_path / "nested"
    nested_folder.mkdir()

    (nested_folder / "guide.md").write_text(
        "FastAPI documentation",
        encoding="utf-8",
    )

    documents = list(read_documents(tmp_path))

    assert len(documents) == 1
    assert documents[0][0].name == "guide.md"
    assert documents[0][1] == "FastAPI documentation"
