from openai import OpenAI
from app.core.config import OPENAI_API_KEY, OPENAI_MODEL

# This uses the OpenAI python client with a simple wrapper.
# If you use a different client or local LLM, replace this module.

_client = OpenAI(api_key=OPENAI_API_KEY)

def get_completion(prompt: str, temperature: float = 0.0, max_tokens: int = 1200):
    # We use chat completion style for clarity:
    response = _client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[{"role":"user", "content": prompt}],
        temperature=temperature,
        max_tokens=max_tokens,
    )
    # ensure keys exist
    try:
        return response.choices[0].message.content
    except Exception:
        return str(response)
