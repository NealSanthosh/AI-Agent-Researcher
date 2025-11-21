from typing import Any, Dict, List
from providers.perplexity_client import PerplexityClient
from providers.gemini_client import GeminiClient

class ResearchAgent:
    """
    Agent that:
    1) Uses Perplexity for up-to-date research.
    2) Uses Gemini to compile the research into a concise answer.
    """

    def __init__(self, perplexity: PerplexityClient | None = None, gemini: GeminiClient | None = None):
        self.perplexity = perplexity or PerplexityClient()
        self.gemini = gemini or GeminiClient()

    def handle_chat(
        self,
        user_message: str,
        conversation_history: List[Dict[str, str]] | None = None,
    ) -> Dict[str, Any]:
        """
        Main entry point for your Flask route.
        `conversation_history` is a list of {role, content} messages from the UI.
        Returns a dict ready to be JSON-serialized.
        """
        # Step 1: Build a compact text history string for Gemini context
        history_texts = []
        if conversation_history:
            for msg in conversation_history[-8:]:
                role = msg.get("role", "user")
                content = msg.get("content", "")
                history_texts.append(f"{role}: {content}")

        # Step 2: Ask Perplexity to research the user question
        system_prompt = (
            "You are a research engine. Your job is to gather accurate, up-to-date, multi-source "
            "information with citations. Do NOT try to be conversational; just provide a structured, "
            "detailed answer with the key facts and reasoning."
        )
        raw_research = self.perplexity.research(
            user_query=user_message,
            system_prompt=system_prompt,
        )

        # Step 3: Ask Gemini to compress / compile into a crisp reply
        concise_answer = self.gemini.compress_answer(
            topic=user_message,
            raw_text=raw_research,
            chat_history=history_texts,
        )

        # Step 4: Return both, in case UI ever wants the detailed research too
        return {
            "answer": concise_answer,
            "debug": {
                "raw_research": raw_research,
            },
        }
