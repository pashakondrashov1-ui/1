"""CLI: generate an AI video script (title + narrations) from a topic.

Usage:
    python -m pixelle_video.cli "5 surprising facts about octopuses"
    python -m pixelle_video.cli "..." --provider deepseek --scenes 6
"""

import argparse
import asyncio
import json
import os

from pixelle_video.llm_presets import get_preset, get_preset_names
from pixelle_video.models.storyboard import Storyboard, StoryboardFrame
from pixelle_video.services.llm_service import LLMService
from pixelle_video.utils.content_generators import generate_narrations_from_topic, generate_title


async def generate_script(
    topic: str,
    provider: str,
    scenes: int,
    min_words: int,
    max_words: int,
) -> Storyboard:
    preset = get_preset(provider)
    if preset is None:
        raise ValueError(f"Unknown provider {provider!r}. Choose from: {', '.join(get_preset_names())}")

    api_key = os.environ.get("PIXELLE_LLM_API_KEY", preset.get("default_api_key", ""))
    llm = LLMService(api_key=api_key, base_url=preset["base_url"], model=preset["model"])

    narrations = await generate_narrations_from_topic(
        llm, topic=topic, n_scenes=scenes, min_words=min_words, max_words=max_words
    )
    title = await generate_title(llm, content=topic)

    return Storyboard(
        title=title,
        topic=topic,
        frames=[StoryboardFrame(index=i, narration=n) for i, n in enumerate(narrations)],
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate an AI video script from a topic")
    parser.add_argument("topic", help="Video topic")
    parser.add_argument("--provider", default="openai", choices=get_preset_names())
    parser.add_argument("--scenes", type=int, default=5)
    parser.add_argument("--min-words", type=int, default=5)
    parser.add_argument("--max-words", type=int, default=20)
    args = parser.parse_args()

    storyboard = asyncio.run(
        generate_script(args.topic, args.provider, args.scenes, args.min_words, args.max_words)
    )

    print(
        json.dumps(
            {"title": storyboard.title, "topic": storyboard.topic, "narrations": storyboard.narrations},
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
