"""Presets for OpenAI-compatible LLM providers.

Mirrors the multi-model support in ATH-MaaS/Pixelle-Video (Qwen, OpenAI,
DeepSeek, Ollama, Moonshot, ...) so the script generator can target any of
them by name.
"""

from typing import Optional, TypedDict


class LLMPreset(TypedDict, total=False):
    name: str
    base_url: str
    model: str
    api_key_url: str
    default_api_key: str


PRESETS: dict[str, LLMPreset] = {
    "openai": {
        "name": "OpenAI",
        "base_url": "https://api.openai.com/v1",
        "model": "gpt-4o",
        "api_key_url": "https://platform.openai.com/api-keys",
    },
    "qwen": {
        "name": "Qwen (DashScope)",
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
        "model": "qwen-max",
        "api_key_url": "https://dashscope.console.aliyun.com/apiKey",
    },
    "deepseek": {
        "name": "DeepSeek",
        "base_url": "https://api.deepseek.com",
        "model": "deepseek-chat",
        "api_key_url": "https://platform.deepseek.com/api_keys",
    },
    "moonshot": {
        "name": "Moonshot (Kimi)",
        "base_url": "https://api.moonshot.cn/v1",
        "model": "moonshot-v1-8k",
        "api_key_url": "https://platform.moonshot.cn/console/api-keys",
    },
    "ollama": {
        "name": "Ollama (local)",
        "base_url": "http://localhost:11434/v1",
        "model": "llama3.2",
        "api_key_url": "",
        "default_api_key": "ollama",
    },
}


def get_preset_names() -> list[str]:
    return list(PRESETS.keys())


def get_preset(name: str) -> Optional[LLMPreset]:
    return PRESETS.get(name)
