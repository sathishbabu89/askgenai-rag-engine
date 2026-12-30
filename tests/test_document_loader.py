from app.ingestion.document_loader import load_pdf


def main():

    file_path = "documents/sample.pdf"

    documents = load_pdf(file_path)

    print(f"Total extracted pages: {len(documents)}")

    for document in documents:

        print("\n----------------------------")

        print("Metadata:")
        print(document["metadata"])

        print("\nExtracted content:")
        print(document["content"][:500])


if __name__ == "__main__":
    main()