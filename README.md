# AI Shorts Pipeline

A public, secret-free template for building recurring AI-assisted Shorts workflows.

This project is extracted from a real self-hosted workflow that plans educational short-form videos, creates scene plans, renders caption timing artifacts, runs quality checks, and prepares upload metadata. The template intentionally ships with deterministic local scripts and **no provider credentials** so creators can adapt it safely.

## What this is

- A reusable skeleton for recurring AI video production pipelines
- Prompt templates for script writing, scene planning, and pre-upload review
- JSON episode specs that are easy to generate from any LLM or scheduler
- Local quality checks for duration, caption safety, scene diversity, and upload metadata
- A render stub that creates manifests/caption files without calling paid APIs or uploading videos

## What this is not

- It does not include private YouTube OAuth tokens or upload credentials
- It does not ship generated video assets, paid fonts, private images, or cookies
- It does not call OpenAI, Anthropic, Gemini, xAI, WaveSpeed, or YouTube by default

## Architecture

```text
scheduler / cron
  -> episode spec
  -> script prompt + LLM/provider of your choice
  -> scene plan prompt + LLM/provider of your choice
  -> TTS / image / I2V provider adapters (bring your own)
  -> render step
  -> quality check
  -> upload preparation
```

The included scripts cover the parts that are safe to publish: planning, metadata, local manifests, and quality checks.

## Quick start

Requires Python 3.11+.

```bash
git clone <your-fork-url>
cd ai-shorts-pipeline
python3 -m unittest discover -s tests -v

python3 scripts/plan_episode.py \
  --episode examples/history_episode.json \
  --out-dir build/example

python3 scripts/render_stub.py \
  --plan build/example/scene_plan.json \
  --script build/example/script.json \
  --out-dir build/example/rendered

python3 scripts/quality_check.py \
  --script build/example/script.json \
  --plan build/example/scene_plan.json \
  --render-manifest build/example/rendered/render_manifest.json \
  --metadata build/example/upload_metadata.json
```

Expected result: a JSON QC report with `ok: true` for the sample episode.

## Repository layout

```text
examples/                  Example episode specs
prompts/                   LLM prompt templates
scripts/                   CLI wrappers
src/ai_shorts_pipeline/    Safe local pipeline helpers
templates/                 Upload/episode templates
docs/                      Architecture, safety, creator workflow
tests/                     Unit tests
```

## Safety defaults

- All provider credentials belong in `.env`, which is gitignored.
- `.env.example` contains names only, never values.
- Upload is deliberately not implemented in this template.
- Generated media should stay under `build/`, `data/`, or `outputs/`, all ignored.
- Quality checks reject obvious visible-text prompt leaks in generated still/image prompts.

## How to adapt

1. Replace `examples/history_episode.json` with your own recurring series spec.
2. Use the prompts in `prompts/` with your preferred LLM.
3. Add provider adapters under `src/ai_shorts_pipeline/providers/` if needed.
4. Keep provider secrets in `.env` and never commit generated artifacts.
5. Add a real renderer/uploader only behind explicit confirmation gates.

## Claude for OSS context

This template is meant to turn a private AI creative automation workflow into reusable OSS: deterministic specs, prompts, quality gates, and safe local scripts that other creators can inspect and run.

## License

MIT — see [LICENSE](./LICENSE).
