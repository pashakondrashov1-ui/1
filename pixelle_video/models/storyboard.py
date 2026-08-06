"""Data models for a generated video script."""

from dataclasses import dataclass, field
from typing import List


@dataclass
class StoryboardFrame:
    index: int
    narration: str


@dataclass
class Storyboard:
    title: str
    topic: str
    frames: List[StoryboardFrame] = field(default_factory=list)

    @property
    def narrations(self) -> List[str]:
        return [frame.narration for frame in self.frames]
