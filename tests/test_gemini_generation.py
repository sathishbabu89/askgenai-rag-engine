from google import genai
from google.genai import types

from app.config.settings import settings

settings.validate()

client = genai.Client(
    api_key=settings.GEMINI_API_KEY,
    http_options=types.HttpOptions(
        timeout=60000
    )
)

try:
    print("Testing Gemini text generation...")
    print(f"Model: {settings.GEMINI_MODEL}")

    response = client.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents="Reply with exactly: Gemini connection successful."
    )

    print("\nResponse received:")

    print(response.text)

except Exception as error:
    print("\nGemini generation failed.")
    print(f"Error type: {type(error).__name__}")
    print(f"Error details: {error}")

finally:
    client.close()