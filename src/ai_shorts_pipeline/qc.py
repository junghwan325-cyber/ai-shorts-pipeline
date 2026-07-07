from __future__ import annotations

from collections import Counter
from pathlib import Path
import re
from typing import Any

TEXT_PATTERNS = [
    r"visible text",
    r"subtitle",
    r"caption",
    r"logo",
    r"watermark",
]

SECRET_KEY_PATTERN = re.compile(
    r"(" 
    r"(?:api[_-]?key|token|secret|oauth|cookie|password|client_secret)[ \t]*[:=][ \t]*['\"]?[^\s'\"#]+"
    r"|xox[baprs]-[A-Za-z0-9-]{8,}"
    r"|sk-[A-Za-z0-9_-]{16,}"
    r"|sk-ant-[A-Za-z0-9_-]{16,}"
    r")",
    re.IGNORECASE,
)


def _total_duration(plan: dict[str, Any]) -> float:
    return round(sum(float(scene.get("duration_seconds") or 0) for scene in plan.get("scenes", [])), 2)


def _scene_focus_repetition(plan: dict[str, Any]) -> list[str]:
    focuses = [str(scene.get("visual_focus", "")).strip().lower() for scene in plan.get("scenes", [])]
    counts = Counter(focuses)
    return [focus for focus, count in counts.items() if focus and count > 1]


def _prompt_lacks_text_guard(prompt: str) -> bool:
    lower = prompt.lower()
    has_no_text_guard = any(f"no {pattern}" in lower for pattern in TEXT_PATTERNS)
    return not has_no_text_guard


def check_package(
    script: dict[str, Any],
    plan: dict[str, Any],
    metadata: dict[str, Any] | None = None,
    render_manifest: dict[str, Any] | None = None,
    min_duration: int = 55,
    max_duration: int = 90,
) -> dict[str, Any]:
    blockers: list[str] = []
    warnings: list[str] = []

    segments = script.get("narration_segments", [])
    scenes = plan.get("scenes", [])
    if not segments:
        blockers.append("script has no narration_segments")
    if not scenes:
        blockers.append("scene plan has no scenes")
    if segments and scenes and len(segments) != len(scenes):
        blockers.append("scene count does not match narration segment count")

    duration = _total_duration(plan)
    if duration < min_duration:
        warnings.append(f"estimated duration {duration}s is below {min_duration}s")
    if duration > max_duration:
        warnings.append(f"estimated duration {duration}s is above {max_duration}s")

    repeated = _scene_focus_repetition(plan)
    if repeated:
        blockers.append("repeated scene visual_focus values: " + ", ".join(repeated[:3]))

    for scene in scenes:
        for key in ("image_prompt", "motion_prompt"):
            prompt = str(scene.get(key, ""))
            if _prompt_lacks_text_guard(prompt):
                blockers.append(f"{scene.get('id', 'scene')} {key} lacks a no-visible-text guard")

    if metadata:
        title = str(metadata.get("title", ""))
        if "#shorts" not in title.lower():
            warnings.append("upload title does not include #shorts")
        if metadata.get("privacy") == "public" and metadata.get("requires_human_review") is not True:
            blockers.append("public upload metadata must require human review")

    if render_manifest:
        if not render_manifest.get("captions_file"):
            blockers.append("render manifest missing captions_file")
        if SECRET_KEY_PATTERN.search(str(render_manifest)):
            blockers.append("render manifest appears to contain secret-like keys")

    if not script.get("fact_check_notes"):
        warnings.append("missing fact_check_notes for educational content")

    return {
        "ok": not blockers,
        "blockers": blockers,
        "warnings": warnings,
        "duration_seconds": duration,
        "scene_count": len(scenes),
    }


def scan_secret_like_text(root: str | Path) -> list[str]:
    root = Path(root)
    hits: list[str] = []
    ignored_dirs = {".git", ".venv", "venv", "build", "data", "outputs", "__pycache__"}
    for path in root.rglob("*"):
        if any(part in ignored_dirs for part in path.parts):
            continue
        if not path.is_file():
            continue
        if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".mp4", ".mp3", ".wav"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if SECRET_KEY_PATTERN.search(text):
            hits.append(str(path.relative_to(root)))
    return hits
