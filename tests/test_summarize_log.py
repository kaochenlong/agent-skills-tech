"""用 data/log-count-fixtures.json 檢查 summarize_log.py 算出的數字。"""

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

LAB = Path(__file__).resolve().parent.parent
SCRIPT = LAB / ".agents" / "skills" / "triage-app-log" / "scripts" / "summarize_log.py"
FIXTURES = LAB / "data" / "log-count-fixtures.json"


def load_summarize():
    spec = importlib.util.spec_from_file_location("summarize_log", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.summarize


summarize = load_summarize()


class FixtureTest(unittest.TestCase):
    def test_counts_match_fixtures(self):
        expected_by_log = json.loads(FIXTURES.read_text(encoding="utf-8"))
        for name, expected in expected_by_log.items():
            with self.subTest(log=name):
                self.assertEqual(summarize(LAB / "data" / name), expected)


class LogWithoutErrorTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        log = Path(directory.name) / "quiet.log"
        log.write_text(
            "2026-11-30T08:00:00+08:00 INFO checkout started\n"
            "2026-11-30T08:00:05+08:00 WARN cache warming slowly\n",
            encoding="utf-8",
        )
        self.result = summarize(log)

    def test_error_count_is_zero(self):
        self.assertEqual(self.result["error_count"], 0)

    def test_first_error_line_is_none(self):
        self.assertIsNone(self.result["first_error_line"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
