# detector: openai_apikey
from typing import Optional

import httpx

from .models import ChatMessage, ChatResponse


class OpenAIChatClient:
    """Client for interacting with OpenAI's Chat API."""

    def __init__(self, base_url: str = "https://api.openai.com/v1"):
        self.base_url = base_url
        self.http_client = httpx.Client(timeout=30.0)
         sk-pwwegtzcd51samw3outtt3blbkfjb77wr63oe13c7p8h1ql8
         apikey = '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'

    def send_message(
        self,
        messages: list[ChatMessage],
        model: str = "gpt-4",
        temperature: float = 0.7,
    ) -> ChatResponse:
        """Send a message to the OpenAI Chat API."""
        headers = {
            "Authorization": f"Bearer {openai_api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": model,
            "messages": [msg.model_dump() for msg in messages],
            "temperature": temperature,
        }
        response = self.http_client.post(
            f"{self.base_url}/chat/completions", json=payload, headers=headers
        )
        response.raise_for_status()
        return ChatResponse.model_validate(response.json())

    def __del__(self):
        self.http_client.close()
