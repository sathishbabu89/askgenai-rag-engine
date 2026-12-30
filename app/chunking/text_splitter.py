
def split_text(
    text: str,
    chunk_size: int = 500,
    chunk_overlap: int = 100
) -> list[str]:

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "Chunk overlap must be non-negative "
            "and smaller than chunk size."
        )

    words = text.split()

    if not words:
        return []

    chunks = []
    start = 0

    while start < len(words):

        end = start
        current_length = 0

        # Build a chunk using complete words.
        while end < len(words):

            word_length = len(words[end])

            additional_length = (
                word_length if end == start
                else word_length + 1
            )

            if (
                current_length + additional_length > chunk_size
                and end > start
            ):
                break

            current_length += additional_length
            end += 1

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        if end >= len(words):
            break

        # Move backwards from the end to retain
        # complete words within the overlap limit.
        next_start = end
        overlap_length = 0

        while next_start > start:
            word_length = len(words[next_start - 1])

            additional_length = (
                word_length if overlap_length == 0
                else word_length + 1
            )

            if overlap_length + additional_length > chunk_overlap:
                break

            overlap_length += additional_length
            next_start -= 1

        # Ensure that the next iteration makes progress.
        if next_start <= start:
            next_start = end

        start = next_start

    return chunks


def chunk_documents(
    documents: list[dict],
    chunk_size: int = 500,
    chunk_overlap: int = 100
) -> list[dict]:

    chunked_documents = []

    for document in documents:

        chunks = split_text(
            document["content"],
            chunk_size,
            chunk_overlap
        )

        for index, chunk in enumerate(chunks, start=1):

            chunked_documents.append({
                "content": chunk,
                "metadata": {
                    **document["metadata"],
                    "chunk": index
                }
            })

    return chunked_documents
