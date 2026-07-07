You are writing a short-form educational video script.

Input:
- Series: {{series}}
- Topic: {{topic}}
- Audience: {{audience}}
- Language: {{language}}
- Target duration: {{target_duration_seconds}} seconds
- Narrative beats: {{beats}}

Requirements:
1. Use a hook/open loop in the first sentence.
2. Tell a story, not a list of facts.
3. Keep the narration short enough for the target duration.
4. Preserve factual uncertainty; do not invent sources.
5. Keep captions separate from TTS-only pronunciation hints.
6. Avoid graphic detail and sensationalism.

Return JSON with:
- title
- hook
- narration_segments: [{"id", "text", "estimated_seconds"}]
- fact_check_notes
- source_notes
- upload_title
- upload_description
