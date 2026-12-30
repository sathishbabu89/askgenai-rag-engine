
from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk_documents(
    documents: list[dict],
    chunk_size: int = 500,
    chunk_overlap: int = 100
) -> list[dict]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""],
        length_function=len,
        add_start_index=True
    )

    chunked_documents = []

    for document in documents:

        chunks = splitter.create_documents(
            texts=[document["content"]],
            metadatas=[document["metadata"]]
        )

        for index, chunk in enumerate(chunks, start=1):

            chunked_documents.append({
                "content": chunk.page_content,
                "metadata": {
                    **chunk.metadata,
                    "chunk": index
                }
            })

    return chunked_documents
