
from app.rag.rag_service import RAGService


def main():

    print("=" * 55)
    print("       AskGenAI - RAG Knowledge Assistant")
    print("=" * 55)

    rag_service = RAGService(top_k=5)

    print("\nAsk questions about your indexed documents.")
    print("Type 'exit' to quit.\n")

    while True:

        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("\nThank you for using AskGenAI!")
            break

        if not question:
            continue

        try:

            answer = rag_service.answer_question(question)

            print("\nAskGenAI:")
            print(answer)
            print("\n" + "-" * 55 + "\n")

        except Exception as error:

            print(f"\nAn error occurred: {error}\n")


if __name__ == "__main__":
    main()
