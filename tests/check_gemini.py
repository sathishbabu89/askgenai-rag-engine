from google import genai
from google.genai import types

from app.config.settings import settings

settings.validate()

client = genai.Client(
    api_key=settings.GEMINI_API_KEY,
    http_options=types.HttpOptions(
        timeout=15000
    )
)

print("Checking Gemini API connectivity...")

try:
    models = client.models.list()

    print("\nModels supporting content generation:\n")

    for model in models:
        actions = model.supported_actions or []

        if "generateContent" in actions:
            print(model.name)

except Exception as error:
    print(f"\nAPI check failed: {type(error).__name__}: {error}")

finally:
    client.close()