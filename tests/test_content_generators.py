import pytest

from pixelle_video.utils.content_generators import (
    _parse_json,
    generate_narrations_from_topic,
    generate_title,
)


class FakeLLM:
    def __init__(self, response: str):
        self.response = response
        self.last_prompt = None

    async def __call__(self, prompt, **kwargs):
        self.last_prompt = prompt
        return self.response


@pytest.mark.asyncio
async def test_generate_narrations_from_topic_happy_path():
    fake = FakeLLM('{"narrations": ["one", "two", "three"]}')
    result = await generate_narrations_from_topic(fake, topic="cats", n_scenes=3)
    assert result == ["one", "two", "three"]


@pytest.mark.asyncio
async def test_generate_narrations_truncates_extra():
    fake = FakeLLM('{"narrations": ["a", "b", "c", "d"]}')
    result = await generate_narrations_from_topic(fake, topic="cats", n_scenes=2)
    assert result == ["a", "b"]


@pytest.mark.asyncio
async def test_generate_narrations_raises_on_missing_key():
    fake = FakeLLM('{"oops": []}')
    with pytest.raises(ValueError):
        await generate_narrations_from_topic(fake, topic="cats", n_scenes=2)


@pytest.mark.asyncio
async def test_generate_narrations_raises_when_too_few():
    fake = FakeLLM('{"narrations": ["a"]}')
    with pytest.raises(ValueError):
        await generate_narrations_from_topic(fake, topic="cats", n_scenes=3)


@pytest.mark.asyncio
async def test_generate_title_short_content_uses_direct_strategy():
    fake = FakeLLM("should not be called")
    title = await generate_title(fake, content="Cats", strategy="auto", max_length=15)
    assert title == "Cats"
    assert fake.last_prompt is None


@pytest.mark.asyncio
async def test_generate_title_long_content_calls_llm():
    fake = FakeLLM('"Amazing Cat Facts About The Ocean"')
    title = await generate_title(fake, content="A" * 30, strategy="auto", max_length=15)
    assert fake.last_prompt is not None
    assert len(title) <= 15


def test_parse_json_handles_code_fence():
    text = '```json\n{"narrations": ["x"]}\n```'
    assert _parse_json(text) == {"narrations": ["x"]}


def test_parse_json_handles_extra_text():
    text = 'Here is the result:\n{"narrations": ["x", "y"]}\nThanks!'
    assert _parse_json(text) == {"narrations": ["x", "y"]}


def test_parse_json_raises_on_garbage():
    with pytest.raises(ValueError):
        _parse_json("not json at all")
