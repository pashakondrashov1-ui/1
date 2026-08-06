"""LLM-backed content generation: topic -> narration script, script -> title."""

import json
import re
from typing import List, Literal

from loguru import logger

from pixelle_video.prompts import build_title_generation_prompt, build_topic_narration_prompt


def _parse_json(text: str) -> dict:
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        pass

    fence_match = re.search(r"```(?:json)?\s*(.*?)```", text, re.DOTALL)
    if fence_match:
        try:
            return json.loads(fence_match.group(1).strip())
        except json.JSONDecodeError:
            pass

    brace_match = re.search(r"\{.*\}", text, re.DOTALL)
    if brace_match:
        return json.loads(brace_match.group(0))

    raise ValueError(f"Could not parse JSON from LLM response: {text[:200]!r}")


async def generate_narrations_from_topic(
    llm_service,
    topic: str,
    n_scenes: int = 5,
    min_words: int = 5,
    max_words: int = 20,
) -> List[str]:
    """Generate narration lines for a short video from a topic using an LLM."""
    logger.info(f"Generating {n_scenes} narrations from topic: {topic}")

    prompt = build_topic_narration_prompt(
        topic=topic, n_storyboard=n_scenes, min_words=min_words, max_words=max_words
    )
    response = await llm_service(prompt, temperature=0.8, max_tokens=2000)
    result = _parse_json(response)

    if "narrations" not in result:
        raise ValueError("Invalid response format: missing 'narrations' key")

    narrations = result["narrations"]
    if not isinstance(narrations, list) or not all(isinstance(n, str) for n in narrations):
        raise ValueError("Invalid response format: 'narrations' must be a list of strings")

    if len(narrations) > n_scenes:
        logger.warning(f"Got {len(narrations)} narrations, taking first {n_scenes}")
        narrations = narrations[:n_scenes]
    elif len(narrations) < n_scenes:
        raise ValueError(f"Expected {n_scenes} narrations, got only {len(narrations)}")

    logger.info(f"Generated {len(narrations)} narrations successfully")
    return narrations


async def generate_title(
    llm_service,
    content: str,
    strategy: Literal["auto", "direct", "llm"] = "auto",
    max_length: int = 15,
) -> str:
    """Generate a short title from a topic or script, reusing content directly when short."""
    content = content.strip()

    if strategy == "direct" or (strategy == "auto" and len(content) <= max_length):
        return content[:max_length]

    prompt = build_title_generation_prompt(content, max_length=max_length)
    response = await llm_service(prompt, temperature=0.7, max_tokens=200)

    title = response.strip().strip("\"'")
    title = title.rstrip(".,!?;:'\"")

    if len(title) > max_length:
        truncated = title[:max_length]
        last_space = truncated.rfind(" ")
        title = truncated[:last_space] if last_space > max_length * 0.6 else truncated
        title = title.rstrip(".,!?;:'\"")

    logger.debug(f"Generated title: '{title}' (length: {len(title)})")
    return title
