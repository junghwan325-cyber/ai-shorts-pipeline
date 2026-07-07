# Architecture

AI Shorts Pipeline is intentionally adapter-first and provider-neutral.

## Data flow

```text
episode.json
  -> script.json
  -> scene_plan.json
  -> render_manifest.json + captions.srt
  -> qc_report.json
  -> upload_metadata.json
```

## Boundaries

The open template keeps safe, reusable pieces in the repository:

- episode specification
- prompt templates
- deterministic local planners
- render manifests and caption stubs
- quality gates

Provider-specific integrations should live behind adapters and should never commit credentials.

## Recommended production gates

1. Script quality check before expensive generation.
2. TTS duration check before image/video generation.
3. Scene diversity check before image-to-video generation.
4. Render manifest check before upload.
5. Human review gate before public upload.
