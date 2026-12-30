
from pathlib import Path

import chromadb


class ChromaStore:

    def __init__(
        self,
        persist_directory: str | None = None,
        collection_name: str = "askgenai_documents"
    ):

        # Default database location: project_root/chroma_db
        if persist_directory is None:
            project_root = Path(__file__).resolve().parents[2]
            persist_directory = str(project_root / "chroma_db")

        self.persist_directory = persist_directory

        # Create or connect to a persistent ChromaDB database.
        self.client = chromadb.PersistentClient(
            path=self.persist_directory
        )

        # Create the collection if it doesn't already exist.
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )

    
    def upsert_chunks(
        self,
        chunks: list[dict],
        embeddings: list[list[float]]
    ) -> None:

        if len(chunks) != len(embeddings):
            raise ValueError(
                "Number of chunks and embeddings must match."
            )

        if not chunks:
            return

        ids = []
        documents = []
        metadatas = []

        #for index, chunk in enumerate(chunks):
        for chunk in chunks:

            metadata = chunk["metadata"]

            chunk_id = (
                f"{metadata['source']}_"
                f"page{metadata['page']}_"
                f"chunk{metadata['chunk']}"
            )

            ids.append(chunk_id)
            documents.append(chunk["content"])
            metadatas.append(metadata)

        self.collection.upsert(
            ids=ids,
            documents=documents,
            embeddings=embeddings,
            metadatas=metadatas
        )

    def get_collection_count(self) -> int:
        return self.collection.count()
