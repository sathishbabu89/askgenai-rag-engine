
from app.retrieval.retriever import Retriever
from app.llm.answer_generator import generate_answer


def main():

    
    question = "What is ISRO's annual budget?"

    print("\nQuestion:", question)

    # Retrieve relevant document chunks.
    retriever = Retriever(top_k=5)
    retrieved_chunks = retriever.retrieve(question)

    print(f"\nRetrieved {len(retrieved_chunks)} chunks.")

    # Generate an answer using retrieved context.
    answer = generate_answer(
        question,
        retrieved_chunks
    )

    print("\nGenerated Answer:\n")
    print(answer)


if __name__ == "__main__":
    main()
