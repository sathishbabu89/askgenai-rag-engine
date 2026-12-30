
from google import genai
from app.config.settings import settings

client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)


def generate_embedding(text: str) -> list[float]:

    if not text.strip():
        raise ValueError("Text cannot be empty.")

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )

    return response.embeddings[0].values
