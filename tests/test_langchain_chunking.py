from app.ingestion.document_loader import load_pdf
from app.chunking.langchain_splitter import chunk_documents


def main():
    documents = load_pdf("documents/sample.pdf")

    chunks = chunk_documents(
        documents,
        chunk_size=500,
        chunk_overlap=100
    )

    print(f"Original pages: {len(documents)}")
    print(f"Generated chunks: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):
        print("\n" + "=" * 60)
        print(f"CHUNK {index}")
        print("=" * 60)
        print("Metadata:", chunk["metadata"])
        print("Content:", chunk["content"])
        print("Character count:", len(chunk["content"]))


if __name__ == "__main__":
    main()