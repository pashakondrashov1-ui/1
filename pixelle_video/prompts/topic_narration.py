"""Prompt template for turning a topic into a short-video narration script."""

TOPIC_NARRATION_PROMPT = """You are a professional short-video scriptwriter.

Write {n_storyboard} narration lines for a short video about the following topic:
"{topic}"

Rules:
- Each narration line must be between {min_words} and {max_words} words.
- Write in the same language as the topic.
- Each line should read naturally as spoken narration for text-to-speech.
- Keep the tone conversational, like explaining something to a friend.
- Vary the opening words across narrations: the same opening word or phrase \
(e.g. "Imagine", "Did you know") may appear at most once across all lines.
- The narrations should flow as a coherent mini-story from introduction to conclusion.

Respond with ONLY a valid JSON object in this exact shape, no extra text:
{{"narrations": ["...", "...", ...]}}
"""


def build_topic_narration_prompt(
    topic: str,
    n_storyboard: int,
    min_words: int,
    max_words: int,
) -> str:
    return TOPIC_NARRATION_PROMPT.format(
        topic=topic,
        n_storyboard=n_storyboard,
        min_words=min_words,
        max_words=max_words,
    )
