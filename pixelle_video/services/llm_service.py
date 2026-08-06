"""Thin async wrapper around any OpenAI-compatible chat completions API."""

from typing import Optional

from openai import AsyncOpenAI


class LLMService:
    def __init__(self, api_key: str, base_url: str, model: str):
        self.api_key = api_key
        self.base_url = base_url
        self.model = model

    def _client(self) -> AsyncOpenAI:
        # Some providers (e.g. Ollama) don't check the key but the SDK requires one.
        return AsyncOpenAI(api_key=self.api_key or "dummy-key", base_url=self.base_url)

    async def __call__(
        self,
        prompt: str,
        *,
        temperature: float = 0.8,
        max_tokens: int = 2000,
        model: Optional[str] = None,
    ) -> str:
        client = self._client()
        response = await client.chat.completions.create(
            model=model or self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return response.choices[0].message.content or ""
