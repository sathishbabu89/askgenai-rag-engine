
from app.vector_store.chroma_store import ChromaStore


store = ChromaStore()

print("ChromaDB initialized successfully!")

print("Collection name:", store.collection.name)

print("Existing document count:", store.get_collection_count())

print("Database location:", store.persist_directory)
