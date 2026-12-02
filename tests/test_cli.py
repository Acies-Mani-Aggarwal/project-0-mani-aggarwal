import json
from pathlib import Path

from app.cli import main


def test_cli_processes_documents_and_writes_json(
    tmp_path: Path,
    monkeypatch,
    capsys,
) -> None:
    input_folder = tmp_path / "documents"
    input_folder.mkdir()

    document = input_folder / "sample.txt"
    document.write_text("one two three four five", encoding="utf-8")

    output_file = tmp_path / "output" / "chunks.json"

    monkeypatch.setattr(
        "sys.argv",
        [
            "document-toolkit",
            str(input_folder),
            "--out",
            str(output_file),
            "--size",
            "3",
            "--overlap",
            "1",
        ],
    )

    main()

    data = json.loads(output_file.read_text(encoding="utf-8"))

    assert len(data) == 2
    assert data[0]["text"] == "one two three"
    assert data[1]["text"] == "three four five"

    summary = capsys.readouterr().out
    assert "Wrote 2 chunks from 1 files" in summary
