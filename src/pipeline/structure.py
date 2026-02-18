from dataclasses import dataclass
from typing import List

@dataclass
class VideoItem:
    title: str
    duration: float
    media_paths: List[str]

@dataclass
class VideoProject:
    theme: str
    items: List[VideoItem]
