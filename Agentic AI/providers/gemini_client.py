import os
from google import genai

class GeminiClient:
    """
    Wrapper around Gemini API for summarization / compilation.
    """

    def __init__(self, api_key: str | None = None, model: str = "gemini-2.5-flash"):
        api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not set")
        self.client = genai.Client(api_key=api_key)
        self.model = model

    def compress_answer(self, topic: str, raw_text: str, chat_history: list[str] | None = None) -> str:
        """
        Use Gemini to turn raw Perplexity output into a concise, crisp explanation.
        """
        history_str = ""
        if chat_history:
            joined = "\n".join(chat_history[-6:])  # small window
            history_str = f"\n\nConversation context:\n{joined}\n"

        prompt = (
            "You are an expert AI that writes concise, clear, accurate explanations for a chat assistant.\n"
            "Given the researched content below, do NOT add new facts; just distill, structure, "
            "and clarify it into a crisp explanation suitable as a reply in a chat.\n"
            "Constraints:\n"
            "- 3–8 short paragraphs or bullet points.\n"
            "- Neutral, factual tone.\n"
            "- Avoid repetition and filler.\n"
            "- Assume a smart college student audience.\n"
            f"\nTopic: {topic}\n"
            f"{history_str}"
            "\nResearched content:\n"
            f"{raw_text}\n"
        )

        resp = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )
        return resp.text
