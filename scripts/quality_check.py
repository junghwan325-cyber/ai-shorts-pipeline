#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai_shorts_pipeline.models import read_json, write_json
from ai_shorts_pipeline.qc import check_package


def main() -> int:
    parser = argparse.ArgumentParser(description="Run local pre-upload quality checks.")
    parser.add_argument("--script", required=True)
    parser.add_argument("--plan", required=True)
    parser.add_argument("--metadata")
    parser.add_argument("--render-manifest")
    parser.add_argument("--min-duration", type=int, default=55)
    parser.add_argument("--max-duration", type=int, default=90)
    parser.add_argument("--report")
    args = parser.parse_args()

    report = check_package(
        script=read_json(args.script),
        plan=read_json(args.plan),
        metadata=read_json(args.metadata) if args.metadata else None,
        render_manifest=read_json(args.render_manifest) if args.render_manifest else None,
        min_duration=args.min_duration,
        max_duration=args.max_duration,
    )
    if args.report:
        write_json(args.report, report)
    else:
        import json

        print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
