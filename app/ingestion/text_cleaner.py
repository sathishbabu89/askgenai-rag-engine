
import re


def clean_text(
    text: str,
    patterns_to_remove: list[str] | None = None
) -> str:
    """
    Clean extracted document text.

    - Normalize line endings.
    - Remove configurable unwanted lines.
    - Remove unnecessary whitespace.
    - Collapse consecutive blank lines.
    """

    if not text:
        return ""

    # Normalize different line-ending formats.
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    cleaned_lines = []

    for line in text.split("\n"):

        line = line.strip()

        if not line:
            if cleaned_lines and cleaned_lines[-1] != "":
                cleaned_lines.append("")
            continue

        # Remove lines matching configured patterns.
        should_remove = any(
            re.fullmatch(pattern, line, re.IGNORECASE)
            for pattern in (patterns_to_remove or [])
        )

        if should_remove:
            continue

        cleaned_lines.append(line)

    return "\n".join(cleaned_lines).strip()


def clean_documents(
    documents: list[dict],
    patterns_to_remove: list[str] | None = None
) -> list[dict]:

    cleaned_documents = []

    for document in documents:

        cleaned_content = clean_text(
            document["content"],
            patterns_to_remove
        )

        if not cleaned_content:
            continue

        cleaned_documents.append({
            "content": cleaned_content,
            "metadata": document["metadata"].copy()
        })

    return cleaned_documents
