"""Controls for blocked, malformed, and valid benchmark responses."""

import io
import json
import unittest
from unittest.mock import patch

from compare_skills import measure


class ComparisonTest(unittest.TestCase):
    def response(self, answer):
        body = {"choices": [{"message": {"content": answer}}]}
        with patch("urllib.request.urlopen", return_value=io.BytesIO(json.dumps(body).encode())):
            return measure("http://localhost/example", "test-model", "", "fixture", 1)

    def test_malformed_and_valid_answers(self):
        for text in ("prose", "null", '{"verdict":"satisfied","reason":""}'):
            with self.subTest(text=text):
                row = self.response(text)
                self.assertEqual(row["status"], "answered")
                self.assertIsNone(row["verdict"])
        row = self.response('{"verdict":"violated","reason":"Observed value exceeds the limit."}')
        self.assertEqual(row["verdict"], "violated")
        self.assertEqual(row["usage"], {})

    def test_transport_failure_is_unscored(self):
        with patch("urllib.request.urlopen", side_effect=TimeoutError("timeout")):
            row = measure("http://localhost/example", "test-model", "", "fixture", 1)
        self.assertEqual(row["status"], "blocked")
        self.assertNotIn("verdict", row)
