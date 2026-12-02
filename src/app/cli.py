import argparse
from pathlib import Path

from app.models import Settings
from app.output import write_chunks
from app.pipeline import process_documents


def main() -> None:
    """Run the document toolkit CLI."""
    parser = argparse.ArgumentParser(description="Read, clean, and chunk documents into JSON.")
    parser.add_argument("folder", type=Path, help="Folder containing documents")
    parser.add_argument(
        "--out",
        type=Path,
        required=True,
        help="Path to the output JSON file",
    )
    parser.add_argument(
        "--size",
        type=int,
        default=200,
        help="Chunk size in words (default: 200)",
    )
    parser.add_argument(
        "--overlap",
        type=int,
        default=40,
        help="Overlap in words (default: 40)",
    )

    args = parser.parse_args()

    settings = Settings(size=args.size, overlap=args.overlap)
    chunks = process_documents(args.folder, settings)
    write_chunks(chunks, args.out)

    file_count = sum(
        1
        for file_path in args.folder.rglob("*")
        if file_path.is_file() and file_path.suffix.lower() in {".txt", ".md"}
    )

    print(f"Wrote {len(chunks)} chunks from {file_count} files to {args.out}")
