from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import json
from typing import Any


@dataclass(frozen=True)
class PublishSpec:
    privacy: str = "private"
    title_template: str = "{{title}} #shorts"
    description: str = ""
    tags: list[str] = field(default_factory=lambda: ["shorts"])


@dataclass(frozen=True)
class EpisodeSpec:
    series: str
    title: str
    topic: str
    audience: str
    language: str
    target_duration_seconds: int
    beats: list[str]
    visual_style: str
    publish: PublishSpec = field(default_factory=PublishSpec)
    safety: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_path(cls, path: str | Path) -> "EpisodeSpec":
        payload = json.loads(Path(path).read_text(encoding="utf-8"))
        publish = PublishSpec(**payload.get("publish", {}))
        return cls(
            series=str(payload["series"]),
            title=str(payload["title"]),
            topic=str(payload["topic"]),
            audience=str(payload.get("audience", "general viewers")),
            language=str(payload.get("language", "en")),
            target_duration_seconds=int(payload.get("target_duration_seconds", 65)),
            beats=[str(item) for item in payload.get("beats", [])],
            visual_style=str(payload.get("visual_style", "cinematic, no visible text")),
            publish=publish,
            safety=dict(payload.get("safety", {})),
        )


@dataclass(frozen=True)
class Scene:
    id: str
    segment_id: str
    visual_focus: str
    camera: str
    image_prompt: str
    motion_prompt: str
    duration_seconds: float


def write_json(path: str | Path, payload: Any) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def read_json(path: str | Path) -> Any:
    return json.loads(Path(path).read_text(encoding="utf-8"))
