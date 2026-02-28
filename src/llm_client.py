"""LLM client using the GitHub Copilot SDK / OpenAI-compatible API."""

import os
from openai import OpenAI


SYSTEM_PROMPT = (
    "You are a chess expert assistant. You analyze chess positions given as FEN strings "
    "and provide clear, concise move suggestions and commentary."
)


class LLMClient:
    """Client for interacting with an LLM via the GitHub Copilot SDK."""

    def __init__(self, model: str = "gpt-4o"):
        self.client = OpenAI(
            api_key=os.getenv("GITHUB_TOKEN", ""),
            base_url="https://models.inference.ai.azure.com",
        )
        self.model = model

    def _chat(self, user_message: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_message},
            ],
            max_tokens=256,
            temperature=0.7,
        )
        return response.choices[0].message.content.strip()

    def get_move_suggestion(self, fen: str) -> str:
        """Request a move suggestion for the given FEN position."""
        prompt = f"Given the following chess position (FEN): {fen}\nSuggest the best next move and explain why briefly."
        return self._chat(prompt)

    def get_commentary(self, fen: str, last_move: str) -> str:
        """Generate commentary for a move that was just played."""
        prompt = (
            f"The player just played '{last_move}'. "
            f"Current position (FEN): {fen}\n"
            "Provide a brief one-sentence commentary on this move."
        )
        return self._chat(prompt)
