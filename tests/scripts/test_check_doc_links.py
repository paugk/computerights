"""Unit tests for scripts/check_doc_links.py."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("cdl", ROOT / "scripts/check_doc_links.py")
cdl = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cdl)


class Classify(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        (self.d / "docs").mkdir()
        (self.d / "docs/a.md").write_text("x")
        (self.d / "specs").mkdir()

    def test_local_ok_and_broken(self):
        self.assertEqual(cdl.classify("README.md", "docs/a.md", self.d), ("LOCAL", None))
        self.assertEqual(cdl.classify("README.md", "docs/a.md#sec", self.d), ("LOCAL", None))
        self.assertEqual(cdl.classify("README.md", "specs/", self.d), ("LOCAL", None))
        self.assertEqual(cdl.classify("docs/a.md", "../specs", self.d), ("LOCAL", None))
        kind, err = cdl.classify("README.md", "docs/missing.md", self.d)
        self.assertEqual(kind, "LOCAL")
        self.assertIn("broken link", err)

    def test_github_navigation(self):
        self.assertEqual(cdl.classify("README.md", "../../issues", self.d), ("GITHUB_NAV", None))
        self.assertEqual(cdl.classify("README.md", "../../actions/workflows/rust-ci.yml", self.d), ("GITHUB_NAV", None))
        kind, err = cdl.classify("README.md", "../../../etc/passwd", self.d)
        self.assertIsNotNone(err)

    def test_external_and_anchor(self):
        self.assertEqual(cdl.classify("README.md", "https://example.org/x", self.d), ("EXTERNAL", None))
        self.assertEqual(cdl.classify("README.md", "#top", self.d), ("ANCHOR", None))

    def test_code_is_ignored(self):
        text = "```\n[x](missing.md)\n```\n`[y](missing2.md)` [z](docs/a.md)"
        self.assertEqual(cdl.LINK_RE.findall(cdl.strip_code(text)), ["docs/a.md"])

    def test_repository_docs(self):
        errors, counts = cdl.check(ROOT)
        self.assertEqual(errors, [])
        self.assertGreater(counts["LOCAL"], 0)


if __name__ == "__main__":
    unittest.main()
