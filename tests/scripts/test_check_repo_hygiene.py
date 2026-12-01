"""Unit tests for scripts/check_repo_hygiene.py."""
import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("check_repo_hygiene", ROOT / "scripts/check_repo_hygiene.py")
h = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(h)


class Paths(unittest.TestCase):
    PROHIBITED = [
        "CLAUDE.md", "sub/CLAUDE.md", "CLAUDE.local.md", ".claude/settings.json",
        ".claude/projects/x/memory/MEMORY.md", "prompts/START.md", ".cursor/rules",
        ".cursorrules", ".aider.chat.history.md", ".continue/config.json", ".windsurfrules",
        "chat.transcript.jsonl", ".env", ".env.local", "deploy/.env.production", "keys/admin.pem",
        "id.key", "id_ed25519", ".stellar/identity/alice.toml", ".local/evidence-original/x.log",
        "secrets/token.txt", "target/release/x.wasm", "db.sqlite3", "scripts/__pycache__/a.pyc",
    ]
    PERMITTED = [
        "README.md", "CONTRIBUTING.md", "LICENSING.md", ".env.example", "docs/architecture/example.md",
        "docs/architecture/overview.md", "specs/invariants.md", "test-vectors/README.md",
        "reviews/W1/evidence/example/run.full.log", "contracts/toolchain-probe/src/lib.rs",
        "Cargo.lock", ".github/workflows/rust-ci.yml", "docs/notes/example.md",
        "docs/prompts-design.md", "keyboard.md", "targets.md", "environment.md", "claude-notes-about-api.md",
    ]

    def test_prohibited(self):
        for p in self.PROHIBITED:
            with self.subTest(p=p):
                self.assertIsNotNone(h.is_prohibited(p))

    def test_permitted(self):
        for p in self.PERMITTED:
            with self.subTest(p=p):
                self.assertIsNone(h.is_prohibited(p))


class GitIntegration(unittest.TestCase):
    def setUp(self):
        self.d = Path(tempfile.mkdtemp())
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "test")
        (self.d / "README.md").write_text("x")
        (self.d / "CLAUDE.md").write_text("x")
        self.git("add", "README.md", "CLAUDE.md")

    def git(self, *a):
        subprocess.run(["git", *a], cwd=self.d, check=True, capture_output=True)

    def test_tracked_prohibited_detected_then_untracked_with_rm_cached(self):
        self.assertEqual(len(h.check(h.git_paths(False, self.d))), 1)
        self.git("rm", "--cached", "-q", "CLAUDE.md")
        self.assertEqual(h.check(h.git_paths(False, self.d)), [])
        # untracked, not ignored -> would be added by `git add -A`
        self.assertEqual(len(h.check(h.git_paths(True, self.d))), 1)
        (self.d / ".gitignore").write_text("CLAUDE.md\n")
        self.assertEqual(h.check(h.git_paths(True, self.d)), [])
        self.assertTrue((self.d / "CLAUDE.md").exists())

    def test_current_repository(self):
        self.assertEqual(h.check(h.git_paths(True, ROOT)), [])


if __name__ == "__main__":
    unittest.main()
