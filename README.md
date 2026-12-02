# Document Toolkit CLI

## Problem

The Document Toolkit CLI reads Markdown and text documents from a folder, cleans their text, and splits them into word-based chunks.

The tool produces a JSON file containing structured chunks that can be used by downstream document-processing and retrieval workflows.

## Design

The application is organized into small modules, each with a single responsibility:

- `reader.py` — recursively reads `.txt` and `.md` files.
- `cleaner.py` — normalizes whitespace and preserves paragraph breaks.
- `chunker.py` — splits cleaned text into word-based chunks with configurable overlap.
- `models.py` — defines the Pydantic `Chunk` and `Settings` models.
- `pipeline.py` — integrates reading, cleaning, chunking, and chunk creation.
- `output.py` — writes the chunks to a JSON file using `model_dump()`.
- `cli.py` — parses command-line arguments and runs the pipeline.
- `__main__.py` — provides the `python -m app` entry point.

Each chunk contains exactly these fields:

- `id` — source path followed by `#` and the chunk position.
- `source` — file path relative to the input folder, using forward slashes.
- `position` — chunk position within the file, starting at 0.
- `text` — the chunk's text.
- `word_count` — the number of words in the chunk.

## Trade-offs

### Chunk size and overlap

The default chunk size is **200 words**, with an overlap of **40 words**.

A 200-word chunk provides a manageable amount of context without making each chunk too large. A 40-word overlap helps preserve context between neighboring chunks, especially when a sentence or related information falls near a chunk boundary.

The chunk size and overlap can be changed through command-line options.

### Include markers

Include markers are preserved as text rather than removed.

Some markers refer to code files that are not present in the document corpus. Keeping them retains the reference to the original source, although the marker itself may appear in the resulting chunk.

### File reading

The reader uses a generator to yield documents one at a time instead of loading every document into memory at once.

## Results

The CLI was tested with a sample text file containing:

`one two three four five`

Using a chunk size of 3 and an overlap of 1 produced 2 chunks:

```json
[
  {
    "id": "sample.txt#0",
    "source": "sample.txt",
    "position": 0,
    "text": "one two three",
    "word_count": 3
  },
  {
    "id": "sample.txt#1",
    "source": "sample.txt",
    "position": 1,
    "text": "three four five",
    "word_count": 3
  }
]
```

The full test suite and code quality checks are run using the commands below.

## How to run

Install the project dependencies:

```bash
uv sync
```

Run the CLI on a folder of documents:

```bash
uv run python -m app <FOLDER> --out chunks.json
```

For example:

```bash
uv run python -m app ./documents --out chunks.json
```

The CLI recursively reads `.txt` and `.md` files from the input folder.

### Optional arguments

```bash
uv run python -m app ./documents --out chunks.json --size 200 --overlap 40
```

| Argument | Default | Description |
|---|---:|---|
| `--out` | Required | Output JSON file path |
| `--size` | 200 | Chunk size in words |
| `--overlap` | 40 | Words shared between neighboring chunks |

The CLI prints a one-line summary after processing.

## Quality checks

Run the tests:

```bash
uv run pytest
```

Run Ruff linting:

```bash
uv run ruff check .
```

Check formatting:

```bash
uv run ruff format --check .
```
