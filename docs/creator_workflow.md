# Creator workflow

## Daily/recurring run

1. Pick or collect a topic.
2. Fill an episode spec from `templates/episode.json`.
3. Generate or draft a script.
4. Generate a scene plan with diverse visual focuses.
5. Produce TTS, still images, and motion clips with your preferred providers.
6. Render captions separately from the generated visuals.
7. Run quality checks.
8. Review the output manually.
9. Upload only after a human approval gate.

## Recommended cron shape

```text
06:30 collect candidate topics
06:40 build script and scene plan
07:00 generate/render privately
07:30 QC + human review notification
20:30 publish only if approved
```

Use your own timezone and publication strategy. Keep the public template provider-neutral.
