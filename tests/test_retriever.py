
from app.retrieval.retriever import Retriever


def main():

    retriever = Retriever(top_k=5)

    question = "Which launch vehicles were developed by ISRO?"

    results = retriever.retrieve(question)

    print("\nQuestion:", question)
    print("\nRetrieved chunks:\n")

    for index, result in enumerate(results, start=1):

        print(f"--- Result {index} ---")
        print("Source:", result["metadata"]["source"])
        print("Page:", result["metadata"]["page"])
        print("Distance:", round(result["distance"], 4))
        print("Content:", result["content"])
        print()


if __name__ == "__main__":
    main()
