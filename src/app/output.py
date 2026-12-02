import json
from pathlib import Path

from app.models import Chunk


def write_chunks(chunks: list[Chunk], output_file: Path) -> None:
    """Write chunks to a JSON file."""
    data = [chunk.model_dump() for chunk in chunks]

    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
