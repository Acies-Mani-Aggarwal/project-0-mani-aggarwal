import json
from pathlib import Path

from app.models import Chunk
from app.output import write_chunks


def test_write_chunks_saves_json_with_expected_fields(
    tmp_path: Path,
) -> None:
    output_file = tmp_path / "chunks.json"

    chunks = [
        Chunk(
            id="sample.md#0",
            source="sample.md",
            position=0,
            text="hello world",
            word_count=2,
        )
    ]

    write_chunks(chunks, output_file)

    saved_data = json.loads(output_file.read_text(encoding="utf-8"))

    assert saved_data == [
        {
            "id": "sample.md#0",
            "source": "sample.md",
            "position": 0,
            "text": "hello world",
            "word_count": 2,
        }
    ]


def test_write_chunks_saves_empty_list(
    tmp_path: Path,
) -> None:
    output_file = tmp_path / "chunks.json"

    write_chunks([], output_file)

    saved_data = json.loads(output_file.read_text(encoding="utf-8"))

    assert saved_data == []
