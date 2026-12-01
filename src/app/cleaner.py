import re


def clean_text(text: str) -> str:
    """Clean whitespace while preserving paragraph breaks."""

    # Normalize Windows and Mac line endings.
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Collapse repeated spaces and tabs.
    text = re.sub(r"[ \t]+", " ", text)

    # Remove trailing whitespace from each line.
    lines = [line.strip() for line in text.split("\n")]

    # Remove leading and trailing empty lines.
    text = "\n".join(lines).strip()

    # Collapse three or more consecutive newlines into two.
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text
