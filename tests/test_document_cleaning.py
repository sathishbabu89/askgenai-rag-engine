
from app.ingestion.document_loader import load_pdf
from app.ingestion.text_cleaner import clean_documents


PDF_PATH = "documents/sample.pdf"

footer_patterns = [
    r"Indian Space Research Organisation \(ISRO\) — Overview Page \d+ of \d+"
]

# Step 1: Extract PDF content.
documents = load_pdf(PDF_PATH)

print(f"Documents before cleaning: {len(documents)}")

# Step 2: Clean extracted content.
cleaned_documents = clean_documents(
    documents,
    patterns_to_remove=footer_patterns
)

print(f"Documents after cleaning: {len(cleaned_documents)}")

# Step 3: Compare original and cleaned text.
for original, cleaned in zip(documents, cleaned_documents):

    print("\n" + "=" * 60)
    print(f"Page: {cleaned['metadata']['page']}")

    print("\nBEFORE CLEANING:")
    print(original["content"][-150:])

    print("\nAFTER CLEANING:")
    print(cleaned["content"][-150:])

    print("\nMetadata:")
    print(cleaned["metadata"])
