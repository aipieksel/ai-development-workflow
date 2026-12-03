"""Sensitive command arguments must not reach optional debug logs."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from workflow_log import redact, safe_argv


class WorkflowLogTests(unittest.TestCase):
    def test_masks_json_body_and_header_arguments(self):
        secret = '{"apiKey":"EXAMPLE-SECRET"}'
        result = safe_argv(["curl", "--data", secret, "--header=Api-Key: EXAMPLE-SECRET"])
        self.assertNotIn("EXAMPLE-SECRET", str(result))
        self.assertEqual(result, ["curl", "--data", "[REDACTED]", "--header=[REDACTED]"])
        self.assertEqual(safe_argv(["curl", "-d" + secret]), ["curl", "-d[REDACTED]"])
        self.assertNotIn("EXAMPLE-SECRET", redact(secret))


if __name__ == "__main__":
    unittest.main()
