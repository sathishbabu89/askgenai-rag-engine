
from app.ingestion.document_loader import load_pdf
from app.ingestion.text_cleaner import clean_documents
from app.chunking.langchain_splitter import chunk_documents
from app.embeddings.embedding_service import generate_embedding
from app.vector_store.chroma_store import ChromaStore


PDF_PATH = "documents/sample.pdf"

FOOTER_PATTERNS = [
    r"Indian Space Research Organisation \(ISRO\) — Overview Page \d+ of \d+"
]


def main():

    print("\nStarting document indexing...\n")

    # Step 1: Load PDF
    documents = load_pdf(PDF_PATH)
    print(f"Pages extracted: {len(documents)}")

    # Step 2: Clean extracted text
    cleaned_documents = clean_documents(
        documents,
        FOOTER_PATTERNS
    )
    print(f"Pages after cleaning: {len(cleaned_documents)}")

    # Step 3: Split documents into chunks
    chunks = chunk_documents(cleaned_documents)
    print(f"Chunks created: {len(chunks)}")

    if not chunks:
        print("No chunks available for indexing.")
        return

    # Step 4: Generate embeddings
    embeddings = []

    for index, chunk in enumerate(chunks, start=1):

        print(f"Generating embedding {index}/{len(chunks)}...")

        embedding = generate_embedding(chunk["content"])
        embeddings.append(embedding)

    print(f"Embeddings generated: {len(embeddings)}")

    # Step 5: Store chunks and embeddings in ChromaDB
    store = ChromaStore()

    store.upsert_chunks(
        chunks,
        embeddings
    )

    print("\nIndexing completed successfully!")
    print(f"Total chunks in ChromaDB: {store.get_collection_count()}")


if __name__ == "__main__":
    main()
