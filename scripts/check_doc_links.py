"""Check relative Markdown links in tracked/added documentation .

- Local links (relative paths, optional #anchor) must resolve to an existing file or directory.
- GitHub navigation links (relative paths that climb above the repository root, such as
  `../../issues` from README.md, which GitHub resolves to repository pages) are listed as
  GITHUB_NAV and not checked against the filesystem; they must be in GITHUB_NAV_ALLOWED.
- Absolute URLs (http/https/mailto) are not fetched.
"""
from __future__ import annotations

import posixpath
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
GITHUB_NAV_ALLOWED = {"milestones", "issues", "actions", "pulls", "projects", "releases", "security"}
EXCLUDE_PREFIXES = ("reviews/W1/evidence/", "reviews/W2/evidence/", "reviews/W3/evidence/", "reviews/W4/evidence/")


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def classify(doc: str, target: str, root: Path) -> tuple[str, str | None]:
    """Return (kind, error) where kind is EXTERNAL, ANCHOR, GITHUB_NAV or LOCAL."""
    if re.match(r"^[a-z][a-z0-9+.-]*:", target):
        return "EXTERNAL", None
    path = target.split("#", 1)[0]
    if not path:
        return "ANCHOR", None
    joined = posixpath.normpath(posixpath.join(posixpath.dirname(doc), path))
    if joined.startswith(".."):
        tail = joined.lstrip("./").split("/")[0]
        if tail in GITHUB_NAV_ALLOWED:
            return "GITHUB_NAV", None
        return "GITHUB_NAV", f"{doc}: link {target!r} leaves the repository and is not an allowed GitHub page"
    if not (root / joined).exists():
        return "LOCAL", f"{doc}: broken link {target!r} (resolved {joined})"
    return "LOCAL", None


def doc_files(root: Path) -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "*.md"],
                         cwd=root, capture_output=True, text=True, check=True).stdout
    return sorted(p for p in out.split("\0") if p and not p.startswith(EXCLUDE_PREFIXES) and (root / p).is_file())


def check(root: Path = ROOT) -> tuple[list[str], dict[str, int]]:
    errors, counts = [], {"LOCAL": 0, "GITHUB_NAV": 0, "EXTERNAL": 0, "ANCHOR": 0}
    for doc in doc_files(root):
        for target in LINK_RE.findall(strip_code((root / doc).read_text())):
            kind, err = classify(doc, target, root)
            counts[kind] += 1
            if err:
                errors.append(err)
    return errors, counts


def main() -> int:
    errors, counts = check()
    for e in errors:
        print(f"FAIL: {e}", file=sys.stderr)
    summary = ", ".join(f"{k}={v}" for k, v in counts.items())
    if errors:
        return 1
    print(f"PASS: documentation links ({summary}); GITHUB_NAV and EXTERNAL links are not fetched")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
