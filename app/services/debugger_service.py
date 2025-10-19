from app.llm.openai_client import get_completion

def debug_logs(logs: str, context: str = None):
    prompt = f"You are a DevOps engineer. Analyze these CI/CD logs and provide concise actionable fixes. Logs:\n\n{logs}\n\nContext:{context}"
    return get_completion(prompt)
