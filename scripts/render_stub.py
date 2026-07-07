#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai_shorts_pipeline.models import read_json
from ai_shorts_pipeline.rendering import render_stub


def main() -> int:
    parser = argparse.ArgumentParser(description="Write render manifest and captions without media APIs.")
    parser.add_argument("--script", required=True)
    parser.add_argument("--plan", required=True)
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()

    manifest = render_stub(read_json(args.script), read_json(args.plan), Path(args.out_dir))
    print(manifest["captions_file"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
