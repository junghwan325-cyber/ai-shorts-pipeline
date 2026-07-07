#!/usr/bin/env python3
from __future__ import annotations

import argparse
from datetime import datetime
from zoneinfo import ZoneInfo


def main() -> int:
    parser = argparse.ArgumentParser(description="Print a safe cron example for a recurring Shorts run.")
    parser.add_argument("--timezone", default="Asia/Seoul")
    parser.add_argument("--hour", type=int, default=6)
    parser.add_argument("--minute", type=int, default=40)
    args = parser.parse_args()

    tz = ZoneInfo(args.timezone)
    now = datetime.now(tz)
    print("# Example cron line; edit paths before using")
    print(f"# Generated at {now.isoformat()}")
    print(
        f"{args.minute} {args.hour} * * * cd /path/to/ai-shorts-pipeline && "
        "python3 scripts/plan_episode.py --episode examples/history_episode.json --out-dir build/daily"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
