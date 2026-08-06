"""Prompt template for generating a short title from a topic or script."""

TITLE_GENERATION_PROMPT = """Generate a short, catchy title for a short video based on \
the content below.

Content:
"{content}"

Rules:
- Maximum {max_length} characters.
- No surrounding quotes, no trailing punctuation.
- Same language as the content.

Respond with ONLY the title text, nothing else.
"""


def build_title_generation_prompt(content: str, max_length: int = 15) -> str:
    return TITLE_GENERATION_PROMPT.format(content=content, max_length=max_length)
