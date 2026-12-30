
from app.llm.gemini_client import generate_response


def generate_answer(
    question: str,
    retrieved_chunks: list[dict]
) -> str:

    if not question.strip():
        raise ValueError("Question cannot be empty.")

    if not retrieved_chunks:
        return (
            "I couldn't find relevant information "
            "in the available documents to answer this question."
        )

    # Build context from retrieved document chunks.
    context_parts = []

    for index, chunk in enumerate(retrieved_chunks, start=1):

        metadata = chunk["metadata"]

        source = metadata.get("source", "Unknown")
        page = metadata.get("page", "Unknown")

        context_parts.append(
            f"""
            [Source {index}]
            Document: {source}
            Page: {page}

            Content:
            {chunk["content"]}
            """
        )

    context = "\n".join(context_parts)

    # Construct the prompt.
    prompt = f"""
You are a helpful AI assistant answering questions
using the supplied document context.

Follow these rules strictly:

1. Answer using only the information in the context.
2. Do not use your external knowledge.
3. Do not invent facts or make unsupported assumptions.
4. If the context does not contain the answer,
   clearly say that the available documents do not
   contain sufficient information.
5. Provide a clear and concise answer.
6. Mention the source document and page number
   wherever possible.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # Generate the answer using Gemini.
    answer = generate_response(prompt)

    return answer
