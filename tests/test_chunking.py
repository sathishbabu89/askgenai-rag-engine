
from app.ingestion.document_loader import load_pdf
from app.chunking.text_splitter import chunk_documents


def main():

    documents = load_pdf("documents/sample.pdf")

    chunked_documents = chunk_documents(
        documents,
        chunk_size=500,
        chunk_overlap=100
    )

    print(f"Original pages: {len(documents)}")
    print(f"Generated chunks: {len(chunked_documents)}")

    for index, chunk in enumerate(chunked_documents, start=1):

        print("\n" + "=" * 60)
        print(f"CHUNK {index}")
        print("=" * 60)

        print("Metadata:")
        print(chunk["metadata"])

        print("\nContent:")
        print(chunk["content"])

        print(f"\nCharacter count: {len(chunk['content'])}")


if __name__ == "__main__":
    main()
