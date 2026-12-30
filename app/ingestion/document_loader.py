from pathlib import Path

from pypdf import PdfReader


def load_pdf(file_path: str) -> list[dict]:

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {path}"
        )

    if path.suffix.lower() != ".pdf":
        raise ValueError(
            "Only PDF documents are supported."
        )

    reader = PdfReader(str(path))

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if not text.strip():
            continue

        document = {
            "content": text.strip(),
            "metadata": {
                "source": path.name,
                "page": page_number,
                "total_pages": len(reader.pages)
            }
        }

        documents.append(document)

    return documents