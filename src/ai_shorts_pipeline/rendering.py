from __future__ import annotations

from pathlib import Path
from typing import Any

from .models import write_json


def _srt_timestamp(seconds: float) -> str:
    millis = int(round(seconds * 1000))
    hours, rem = divmod(millis, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    secs, ms = divmod(rem, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{ms:03d}"


def build_caption_stub(script: dict[str, Any], plan: dict[str, Any]) -> str:
    rows = []
    start = 0.0
    segment_by_id = {s.get("id"): s for s in script.get("narration_segments", [])}
    for index, scene in enumerate(plan.get("scenes", []), start=1):
        duration = float(scene.get("duration_seconds") or 4.0)
        end = start + duration
        segment = segment_by_id.get(scene.get("segment_id"), {})
        text = str(segment.get("text") or scene.get("visual_focus") or "")
        rows.append(f"{index}\n{_srt_timestamp(start)} --> {_srt_timestamp(end)}\n{text}\n")
        start = end
    return "\n".join(rows)


def render_stub(script: dict[str, Any], plan: dict[str, Any], out_dir: str | Path) -> dict[str, Any]:
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    captions_path = out_dir / "captions.srt"
    captions_path.write_text(build_caption_stub(script, plan), encoding="utf-8")
    manifest = {
        "renderer": "stub",
        "video_file": None,
        "captions_file": str(captions_path),
        "scene_count": len(plan.get("scenes", [])),
        "notes": "This template renderer writes captions and a manifest only; no media providers are called.",
    }
    write_json(out_dir / "render_manifest.json", manifest)
    return manifest
