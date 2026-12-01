from collections.abc import Iterator
from pathlib import Path


def read_documents(folder: Path) -> Iterator[tuple[Path, str]]:
    """Read Markdown and text files recursively from a folder."""
    for file_path in sorted(folder.rglob("*")):
        if file_path.is_file() and file_path.suffix.lower() in {".md", ".txt"}:
            yield file_path, file_path.read_text(encoding="utf-8")
