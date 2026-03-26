import json
import os
from ollama import Client

# Initialize the Ollama client
OLLAMA_URL = os.getenv("OLLAMA_HOST", "localhost:11434")
client = Client(host=OLLAMA_URL)
MODEL_NAME = "llama3.1:8b"


def translate_content(content: str) -> tuple[bool, str]:
    context = """You are a language classification and translation assistant.
    Analyze the user's text and provide a JSON response with two keys:
    1. "is_english": a boolean (true if the text is primarily English, false otherwise).
    2. "translation": a string (the English translation of the text. If it is already in English, output the original text).
    Respond ONLY with valid JSON."""

    try:
        response = client.chat(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": context},
                {"role": "user", "content": content}
            ],
            format="json"
        )

        result_text = response.message.content.strip()
        result = json.loads(result_text)

        is_english = result.get("is_english", False)
        translation = result.get("translation", "")

        # Enforce type checking
        if not isinstance(is_english, bool):
            is_english = str(is_english).lower() in ['true', '1', 'yes']
        if not isinstance(translation, str):
            translation = str(translation)

        return is_english, translation

    except Exception:
        # FALLBACK: If the LLM gives gibberish, times out, or returns bad JSON,
        # simply assume it's English and return the original content.
        return True, content
