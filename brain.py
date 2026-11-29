import requests
from core.config import (
    OPENAI_API_KEY, OPENAI_BASE_URL, OPENAI_MODEL,
    LOCAL_BASE_URL, LOCAL_MODEL
)

SYSTEM_PROMPT = (
    "You are JARVIS, a helpful, precise, friendly personal AI assistant. "
    "Be honest about uncertainty. Never claim to have performed an action "
    "unless the application actually performed it. Ask for confirmation "
    "before consequential actions."
)

class JarvisBrain:
    def __init__(self, memory):
        self.memory = memory

    def reply(self, prompt, mode="cloud"):
        self.memory.add("user", prompt)
        if mode == "local":
            answer = self._request(LOCAL_BASE_URL, LOCAL_MODEL, prompt, None)
        else:
            if not OPENAI_API_KEY:
                return ("Cloud AI is not configured yet. Add your API key as the "
                        "OPENAI_API_KEY environment variable, or switch to local mode.")
            answer = self._request(
                OPENAI_BASE_URL, OPENAI_MODEL, prompt, OPENAI_API_KEY
            )
        self.memory.add("assistant", answer)
        return answer

    def _request(self, base_url, model, prompt, api_key):
        headers = {"Content-Type": "application/json"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        messages.extend(self.memory.recent(12))
        # The latest user message is already in memory.
        payload = {"model": model, "messages": messages, "temperature": 0.7}
        response = requests.post(
            base_url.rstrip("/") + "/chat/completions",
            headers=headers, json=payload, timeout=60
        )
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()
