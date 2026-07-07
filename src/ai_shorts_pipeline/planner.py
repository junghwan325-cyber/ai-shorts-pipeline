from __future__ import annotations

from datetime import datetime, timezone

from .models import EpisodeSpec

TEXT_FREE_GUARD = (
    "No visible text, no subtitles, no captions, no letters, no numbers, "
    "no logos, no labels, no signs, no watermarks, no fake writing."
)

CAMERAS = [
    "slow push-in from a wide establishing shot",
    "gentle side tracking shot",
    "high-angle reveal with warm light",
    "close-up on hands and objects, shallow depth of field",
    "wide closing shot with atmospheric motion",
]


def estimate_segment_seconds(text: str) -> float:
    # A simple deterministic estimate for template planning. Real pipelines should replace
    # this with TTS timing output.
    words = max(1, len(text.split()))
    return round(max(4.0, words / 2.35), 2)


def build_script(spec: EpisodeSpec) -> dict:
    beats = spec.beats or [
        "Open with a curiosity hook.",
        "Explain context.",
        "Reveal the turn.",
        "Explain the consequence.",
        "Close with meaning.",
    ]
    per_segment = round(spec.target_duration_seconds / len(beats), 2)
    segments = []
    for index, beat in enumerate(beats, start=1):
        text = beat.rstrip(".") + f" — {spec.topic}."
        segments.append(
            {
                "id": f"seg-{index:02d}",
                "text": text,
                # Use the target duration for the template plan. Real pipelines should replace
                # this with measured TTS timings before rendering.
                "estimated_seconds": per_segment,
            }
        )
    return {
        "series": spec.series,
        "title": spec.title,
        "topic": spec.topic,
        "language": spec.language,
        "hook": segments[0]["text"],
        "narration_segments": segments,
        "target_duration_seconds": spec.target_duration_seconds,
        "fact_check_notes": [
            "Replace template notes with verified sources before public publication."
        ],
        "source_notes": [],
        "created_at": datetime.now(timezone.utc).isoformat(),
    }


def build_scene_plan(spec: EpisodeSpec, script: dict) -> dict:
    scenes = []
    segments = script.get("narration_segments", [])
    for index, segment in enumerate(segments, start=1):
        focus = f"beat {index}: {segment['text'].split('—')[0].strip().lower()}"
        camera = CAMERAS[(index - 1) % len(CAMERAS)]
        base = (
            f"{spec.visual_style}. {focus}. Historical educational illustration, "
            f"vertical 9:16 composition, cinematic depth, family friendly. {TEXT_FREE_GUARD}"
        )
        scenes.append(
            {
                "id": f"scene-{index:02d}",
                "segment_id": segment["id"],
                "visual_focus": focus,
                "camera": camera,
                "image_prompt": base,
                "motion_prompt": (
                    f"Subtle motion for {focus}; {camera}; no dialogue, no narration, "
                    f"no generated speech, no visible text."
                ),
                "duration_seconds": float(segment.get("estimated_seconds", 6.0)),
            }
        )
    return {
        "series": spec.series,
        "title": spec.title,
        "scenes": scenes,
        "continuity_notes": spec.visual_style,
        "text_free_guard": TEXT_FREE_GUARD,
    }


def build_upload_metadata(spec: EpisodeSpec) -> dict:
    title = spec.publish.title_template.replace("{{title}}", spec.title)
    return {
        "title": title,
        "description": spec.publish.description,
        "privacy": spec.publish.privacy,
        "tags": spec.publish.tags,
        "made_for_kids": False,
        "requires_human_review": True,
    }
