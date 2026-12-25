import requests

def chat(messages, model, api_key=None, online=False):
    if online and not api_key:
        raise ValueError("OpenRouter API key required")
    url = "https://openrouter.ai/api/v1/chat/completions" if online else "http://127.0.0.1:11434/v1/chat/completions"
    headers = {"Authorization": "Bearer " + api_key} if online else {}
    response = requests.post(url, headers=headers, json={"model": model, "messages": messages, "stream": False}, timeout=120)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]
