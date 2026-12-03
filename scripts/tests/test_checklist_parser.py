"""Both checklist publishers use the same fenced Markdown parsing."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = (ROOT / "scripts/checklist_payload.py",
           ROOT / "commands/quick-task/scripts/checklist_payload.py")


class ChecklistParserTests(unittest.TestCase):
    def test_both_publishers_ignore_fences_and_preserve_continuations(self):
        with tempfile.TemporaryDirectory() as temporary:
            checklist = Path(temporary) / "checklist.md"
            checklist.write_text("```markdown\n- [x] R9 fake\n```\n- [~] R1 Real item\n  with detail\n")
            payloads = []
            for script in SCRIPTS:
                result = subprocess.run([sys.executable, "-B", str(script), "--checklist", str(checklist),
                                         "--id", "test"], capture_output=True, text=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                payloads.append(json.loads(result.stdout))
            self.assertEqual(payloads[0], payloads[1])
            self.assertEqual(payloads[0]["items"], [{"id": "R1", "text": "R1 Real item with detail",
                                                    "status": "in_progress"}])


if __name__ == "__main__":
    unittest.main()
