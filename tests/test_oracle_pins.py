"""A pinned oracle must be used, or generation must stop."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from brickbench import adapter


class OraclePins(unittest.TestCase):
    def choose(self, split, task, systems):
        """Run generate() for one task and return the oracle_source it records."""
        ds_split = adapter.DATASET_SPLIT.get(split, split)
        builds = {task: [(s, ds_split, task, [f"{s}/model.mpd"]) for s in systems]}
        with tempfile.TemporaryDirectory() as tmp:
            tasks = Path(tmp) / "benchmark" / split / "tasks.json"
            tasks.parent.mkdir(parents=True)
            tasks.write_text(json.dumps([{"id": task, "prompt": "p"}]))
            with (mock.patch.object(adapter, "published_builds", return_value=builds),
                  mock.patch.object(adapter, "download_oracle", return_value=[]),
                  mock.patch.object(adapter, "write_task") as write):
                adapter.generate(Path(tmp) / "out", upstream=Path(tmp), cache_dir=Path(tmp), splits=[split],
                                 task_ids=None, limit=None, overwrite=False, template=Path(tmp),
                                 agent_timeout_sec=1, verifier_timeout_sec=1)
        return write.call_args.kwargs["oracle_source"]

    def test_pinned_build_is_used(self):
        for split, task in (("set", "set-015"), ("alt-build", "alt-046")):
            with self.subTest(task):
                source = self.choose(split, task, ["sol61", "opus55"])
                self.assertEqual((source["system"], source["pinned"]), ("opus55", True))

    def test_missing_pinned_build_stops(self):
        for split, task in (("set", "set-015"), ("alt-build", "alt-046")):
            with self.subTest(task), self.assertRaisesRegex(SystemExit, f"pinned oracle opus55 for {task}"):
                self.choose(split, task, ["sol61"])

    def test_first_build_is_used_without_a_pin(self):
        source = self.choose("model", "model-001", ["sol61", "opus55"])
        self.assertEqual((source["system"], source["pinned"]), ("sol61", False))


if __name__ == "__main__":
    unittest.main()
