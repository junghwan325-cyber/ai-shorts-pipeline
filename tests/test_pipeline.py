from __future__ import annotations

from pathlib import Path
import json
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from ai_shorts_pipeline.models import EpisodeSpec
from ai_shorts_pipeline.planner import build_scene_plan, build_script, build_upload_metadata
from ai_shorts_pipeline.qc import check_package, scan_secret_like_text
from ai_shorts_pipeline.rendering import render_stub


class PipelineTemplateTests(unittest.TestCase):
    def test_sample_episode_builds_and_passes_qc(self) -> None:
        spec = EpisodeSpec.from_path(ROOT / "examples/history_episode.json")
        script = build_script(spec)
        plan = build_scene_plan(spec, script)
        metadata = build_upload_metadata(spec)
        with tempfile.TemporaryDirectory() as td:
            manifest = render_stub(script, plan, td)
            report = check_package(script, plan, metadata, manifest)
        self.assertTrue(report["ok"], report)
        self.assertEqual(report["scene_count"], len(script["narration_segments"]))
        self.assertIn("#shorts", metadata["title"].lower())

    def test_repeated_scene_focus_is_blocked(self) -> None:
        script = {"narration_segments": [{"id": "a", "text": "one"}, {"id": "b", "text": "two"}]}
        scene = {
            "visual_focus": "same table",
            "image_prompt": "warm scene, no visible text",
            "motion_prompt": "slow movement, no visible text",
            "duration_seconds": 30,
        }
        plan = {"scenes": [{"id": "s1", "segment_id": "a", **scene}, {"id": "s2", "segment_id": "b", **scene}]}
        report = check_package(script, plan)
        self.assertFalse(report["ok"])
        self.assertTrue(any("repeated scene" in item for item in report["blockers"]))

    def test_cli_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "build"
            subprocess.run(
                [sys.executable, str(ROOT / "scripts/plan_episode.py"), "--episode", str(ROOT / "examples/history_episode.json"), "--out-dir", str(out)],
                check=True,
                cwd=ROOT,
            )
            subprocess.run(
                [sys.executable, str(ROOT / "scripts/render_stub.py"), "--script", str(out / "script.json"), "--plan", str(out / "scene_plan.json"), "--out-dir", str(out / "rendered")],
                check=True,
                cwd=ROOT,
            )
            qc = subprocess.run(
                [sys.executable, str(ROOT / "scripts/quality_check.py"), "--script", str(out / "script.json"), "--plan", str(out / "scene_plan.json"), "--render-manifest", str(out / "rendered/render_manifest.json"), "--metadata", str(out / "upload_metadata.json")],
                check=True,
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            self.assertIn('"ok": true', qc.stdout)

    def test_secret_scan_allows_env_example_only(self) -> None:
        hits = scan_secret_like_text(ROOT)
        allowed = {".env.example", "README.md", "docs/safety.md", "tests/test_pipeline.py", "src/ai_shorts_pipeline/qc.py"}
        unexpected = [hit for hit in hits if hit not in allowed and not hit.startswith("prompts/")]
        self.assertEqual([], unexpected)


if __name__ == "__main__":
    unittest.main()
