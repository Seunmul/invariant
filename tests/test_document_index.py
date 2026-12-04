"""Regression and negative controls for document dependency indexing."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "scripts/generate_document_index.py"


class DocumentIndexTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.project = Path(temporary.name)

    def write_doc(self, name, doc_id, dependencies):
        path = self.project / "docs" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            f"---\nid: {doc_id}\ntitle: {doc_id}\nstatus: active\n"
            f"revision: 1\nscope: test\ndepends_on: {json.dumps(dependencies)}\n---\n"
            f"\n# {doc_id}\n",
            encoding="utf-8",
        )

    def run_generator(self, *args):
        return subprocess.run(
            [sys.executable, str(GENERATOR), "--root", str(self.project), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_generate_and_detect_stale_index(self):
        self.write_doc("01-first.md", "TEST-001", [])
        self.write_doc("02-second.md", "TEST-002", ["TEST-001"])
        result = self.run_generator()
        self.assertEqual(result.returncode, 0, result.stderr)
        documents = json.loads((self.project / ".index.json").read_text())["documents"]
        self.assertEqual(documents[1]["depends_on"], ["TEST-001"])
        dot = (self.project / "assets/document-graph.dot").read_text()
        self.assertIn('"TEST-001" -> "TEST-002"', dot)
        self.assertIn('labelloc=t, label="Engineering document dependency graph"', dot)
        self.assertIn("Legend:", dot)
        self.assertIn("subgraph cluster_legend", dot)
        self.assertIn('__legend_prerequisite -> __legend_dependent [label=" required by"', dot)
        self.assertEqual(self.run_generator("--check").returncode, 0)
        self.write_doc("02-second.md", "TEST-002", [])
        self.assertNotEqual(self.run_generator("--check").returncode, 0)
        self.assertEqual(self.run_generator().returncode, 0)
        self.assertEqual(self.run_generator("--check").returncode, 0)

    def test_reject_unknown_dependency(self):
        self.write_doc("01-first.md", "TEST-001", ["MISSING-001"])
        result = self.run_generator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unknown dependency", result.stderr)
        self.assertFalse((self.project / ".index.json").exists())

    def test_reject_self_dependency(self):
        self.write_doc("01-first.md", "TEST-001", ["TEST-001"])
        self.assertIn("self-dependency", self.run_generator().stderr)

    def test_reject_dependency_cycle(self):
        self.write_doc("01-first.md", "TEST-001", ["TEST-002"])
        self.write_doc("02-second.md", "TEST-002", ["TEST-001"])
        result = self.run_generator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Dependency cycle", result.stderr)

    def test_reject_duplicate_ids_and_references(self):
        self.write_doc("01-first.md", "TEST-001", [])
        self.write_doc("02-second.md", "TEST-001", [])
        self.assertIn("duplicate document ID", self.run_generator().stderr)
        self.write_doc("02-second.md", "TEST-002", ["TEST-001", "TEST-001"])
        self.assertIn("unique document IDs", self.run_generator().stderr)

    def test_invalid_metadata_and_approved_exception(self):
        (self.project / "docs").mkdir()
        path = self.project / "docs/01-invalid.md"
        path.write_text(
            "---\nid: INVALID\ntitle: Test\nstatus: nonsense\nrevision: 0\nscope: test\n---\n# Test\n"
        )
        result = self.run_generator()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("invalid stable document ID", result.stderr)
        self.assertIn("invalid status", result.stderr)
        self.assertIn("revision must be a positive integer", result.stderr)
        self.assertFalse((self.project / ".index.json").exists())
        (self.project / ".invariant").mkdir()
        (self.project / ".invariant/exceptions.json").write_text(
            '[{"path":"docs/01-invalid.md","reason":"Approved external format"}]'
        )
        self.assertEqual(self.run_generator().returncode, 0)
        self.assertEqual(json.loads((self.project / ".index.json").read_text())["documents"], [])

    def test_checkout_index_current(self):
        result = subprocess.run(
            [sys.executable, str(GENERATOR), "--root", str(ROOT), "--check"],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
