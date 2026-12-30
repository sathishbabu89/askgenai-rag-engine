
from app.retrieval.retriever import Retriever
from app.llm.answer_generator import generate_answer


class RAGService:

    def __init__(self, top_k: int = 5):

        self.retriever = Retriever(top_k=top_k)

    def answer_question(self, question: str) -> str:

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        # Step 1: Retrieve relevant document chunks
        retrieved_chunks = self.retriever.retrieve(question)

        # Step 2: Generate an answer using retrieved context
        answer = generate_answer(
            question,
            retrieved_chunks
        )

        return answer
