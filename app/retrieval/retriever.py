
from app.embeddings.embedding_service import generate_embedding
from app.vector_store.chroma_store import ChromaStore


class Retriever:

    def __init__(self, top_k: int = 3):

        self.top_k = top_k
        self.store = ChromaStore()

    def retrieve(self, question: str) -> list[dict]:

        if not question.strip():
            raise ValueError("Question cannot be empty.")

        # Step 1: Convert the question into an embedding
        question_embedding = generate_embedding(question)

        # Step 2: Search ChromaDB
        results = self.store.collection.query(
            query_embeddings=[question_embedding],
            n_results=self.top_k,
            include=["documents", "metadatas", "distances"]
        )

        # Step 3: Format the retrieved results
        retrieved_chunks = []

        for index in range(len(results["documents"][0])):

            retrieved_chunks.append({
                "content": results["documents"][0][index],
                "metadata": results["metadatas"][0][index],
                "distance": results["distances"][0][index]
            })

        return retrieved_chunks
