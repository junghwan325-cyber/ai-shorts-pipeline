#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai_shorts_pipeline.models import EpisodeSpec, write_json
from ai_shorts_pipeline.planner import build_scene_plan, build_script, build_upload_metadata


def main() -> int:
    parser = argparse.ArgumentParser(description="Create local script/scene-plan artifacts.")
    parser.add_argument("--episode", required=True, help="Path to episode JSON spec")
    parser.add_argument("--out-dir", required=True, help="Output directory")
    args = parser.parse_args()

    spec = EpisodeSpec.from_path(args.episode)
    out_dir = Path(args.out_dir)
    script = build_script(spec)
    plan = build_scene_plan(spec, script)
    metadata = build_upload_metadata(spec)

    write_json(out_dir / "script.json", script)
    write_json(out_dir / "scene_plan.json", plan)
    write_json(out_dir / "upload_metadata.json", metadata)
    print(f"wrote {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
