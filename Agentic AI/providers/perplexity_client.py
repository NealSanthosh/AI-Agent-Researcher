import os
import requests

PERPLEXITY_API_URL = "https://api.perplexity.ai/chat/completions"

class PerplexityClient:
    """
    Thin wrapper around Perplexity chat completions API.
    Uses sonar/sonar-pro for web-backed research.
    """

    def __init__(self, api_key: str | None = None, model: str = "sonar-pro"):
        self.api_key = api_key or os.getenv("PERPLEXITY_API_KEY")
        if not self.api_key:
            raise ValueError("PERPLEXITY_API_KEY not set")
        self.model = model

    def research(self, user_query: str, system_prompt: str | None = None) -> str:
        """
        Run a research-style query and return the raw answer text from Perplexity.
        """
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": user_query})

        payload = {
            "model": self.model,
            "messages": messages,
            # Turn on web search; tweak options as needed
            "search_domain_filter": [],          # e.g. ["wikipedia.org"]
            "search_recency_filter": "month",    # "day" | "week" | "month"
        }

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        resp = requests.post(PERPLEXITY_API_URL, json=payload, headers=headers, timeout=60)
        resp.raise_for_status()
        data = resp.json()

        # Perplexity follows OpenAI-style chat completions format
        return data["choices"][0]["message"]["content"]
