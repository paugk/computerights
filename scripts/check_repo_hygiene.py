"""Repository hygiene guard.

Fails if Git tracks (or, with --include-untracked, would add via `git add -A`) files that are
private AI-assistant configuration or sensitive local development artifacts.

It does NOT judge provenance: specifications, architecture docs, test vectors, evidence logs
and source files are allowed regardless of whether they were produced with AI assistance.
"""
from __future__ import annotations

import fnmatch
import subprocess
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]

# (pattern, reason). Patterns match the full path or any path component (see is_prohibited).
PROHIBITED: list[tuple[str, str]] = [
    ("CLAUDE.md", "assistant instructions"),
    ("CLAUDE.local.md", "assistant instructions"),
    (".claude", "assistant configuration/memory directory"),
    ("prompts", "assistant prompt directory"),
    (".cursor", "assistant configuration"),
    (".cursorrules", "assistant configuration"),
    (".aider*", "assistant configuration/history"),
    (".continue", "assistant configuration"),
    (".windsurfrules", "assistant configuration"),
    (".codex", "assistant configuration"),
    ("*.transcript.*", "conversation transcript"),
    (".env", "local environment file"),
    (".env.*", "local environment file"),
    ("*.pem", "key material"),
    ("*.key", "key material"),
    ("*.p12", "key material"),
    ("id_rsa*", "key material"),
    ("id_ed25519*", "key material"),
    (".stellar", "Stellar CLI local identities"),
    (".local", "local raw evidence / private files"),
    ("secrets", "secrets directory"),
    ("target", "build output"),
    ("*.sqlite*", "local database"),
    ("__pycache__", "Python cache"),
]
ALLOWED_EXACT_NAMES = {".env.example"}


def is_prohibited(path: str) -> str | None:
    p = PurePosixPath(path)
    if p.name in ALLOWED_EXACT_NAMES:
        return None
    for part in p.parts:
        for pattern, reason in PROHIBITED:
            if fnmatch.fnmatchcase(part, pattern):
                return f"{path}: {reason} (matches {pattern!r})"
    return None


def git_paths(include_untracked: bool, root: Path = ROOT) -> list[str]:
    def run(*args: str) -> list[str]:
        out = subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True).stdout
        return [x for x in out.split("\0") if x]
    # The index reflects `git rm --cached` immediately, so --cached lists what the next commit tracks.
    paths = run("ls-files", "-z", "--cached")
    if include_untracked:
        paths += run("ls-files", "-z", "--others", "--exclude-standard")
    return sorted(set(paths))


def check(paths: list[str]) -> list[str]:
    return [r for r in (is_prohibited(x) for x in paths) if r]


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    include_untracked = "--include-untracked" in argv
    problems = check(git_paths(include_untracked))
    for p in problems:
        print(f"FAIL: {p}", file=sys.stderr)
    if problems:
        return 1
    scope = "tracked + untracked-not-ignored" if include_untracked else "tracked"
    print(f"PASS: repository hygiene ({scope} paths)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
