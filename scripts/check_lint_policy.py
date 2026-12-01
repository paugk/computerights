"""Lightweight guard for the first-party Rust lint policy .

Scope of the guarantee: ONLY first-party source files tracked under contracts/ and crates/
(*.rs) and the Cargo manifests of this repository. It does NOT inspect dependencies or
macro-expanded code (e.g. soroban-sdk's #[contractimpl] emits #[allow(unsafe_code)]); it
does not prove that the dependency tree or the expanded program is free of `unsafe`.

Fails when first-party code:
  - uses the `unsafe` keyword (blocks, fns, impls, traits, extern);
  - weakens policy lints via #[allow]/#[expect]/#[warn] or #![...] on unsafe_code,
    clippy::float_arithmetic or clippy::arithmetic_side_effects;
  - sets those lints to allow/warn in a Cargo.toml [lints] table;
  - is a workspace member without `[lints] workspace = true`.
Exemptions require an approved architecture decision record (ADR) and an entry in docs/architecture/lint-exemptions.json
({"path": ..., "rule": ..., "adr": "ADR-XXXX"}); the file ships empty.
"""
from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIRS = ("contracts", "crates")
POLICY_LINTS = ("unsafe_code", "clippy::float_arithmetic", "clippy::arithmetic_side_effects")
WEAKEN_RE = re.compile(r"#!?\[\s*(allow|expect|warn)\s*\(([^\]]*)\)\s*\]", re.S)
UNSAFE_RE = re.compile(r"\bunsafe\b")


def strip_comments_and_strings(src: str) -> str:
    """Remove comments and string/char literals so keywords inside them are ignored.
    Approximate (raw strings with many #'s are handled up to r###"..."###)."""
    pattern = re.compile(
        r'//[^\n]*|/\*.*?\*/|r(#{0,3})".*?"\1|b?"(?:\\.|[^"\\])*"|b?\'(?:\\.|[^\'\\])\'',
        re.S,
    )
    return pattern.sub(lambda m: "\n" * m.group(0).count("\n"), src)


def check_source(path: str, src: str) -> list[tuple[str, str]]:
    code = strip_comments_and_strings(src)
    out = []
    for m in UNSAFE_RE.finditer(code):
        line = code.count("\n", 0, m.start()) + 1
        out.append(("unsafe-keyword", f"{path}:{line}: `unsafe` in first-party code"))
    for m in WEAKEN_RE.finditer(code):
        names = {n.strip() for n in m.group(2).split(",")}
        for lint in POLICY_LINTS:
            if lint in names:
                line = code.count("\n", 0, m.start()) + 1
                out.append((lint, f"{path}:{line}: #[{m.group(1)}({lint})] weakens policy"))
    return out


def check_manifest(path: str, data: dict, is_member: bool) -> list[tuple[str, str]]:
    out = []
    tables = [data.get("lints", {}), data.get("workspace", {}).get("lints", {})]
    for t in tables:
        if not isinstance(t, dict):
            continue
        for group in ("rust", "clippy"):
            for name, level in (t.get(group) or {}).items():
                full = name if group == "rust" else f"clippy::{name}"
                lvl = level.get("level") if isinstance(level, dict) else level
                if full in POLICY_LINTS and lvl in ("allow", "warn"):
                    out.append((full, f"{path}: {full} = {lvl!r} weakens policy"))
    if is_member and data.get("lints", {}).get("workspace") is not True:
        out.append(("workspace-lints", f"{path}: member crate must declare [lints] workspace = true"))
    return out


def load_exemptions(root: Path) -> set[tuple[str, str]]:
    p = root / "docs/architecture/lint-exemptions.json"
    if not p.exists():
        return set()
    entries = json.loads(p.read_text())
    for e in entries:
        if not re.fullmatch(r"ADR-\d{4}", e.get("adr", "")):
            raise SystemExit(f"invalid exemption without ADR: {e}")
    return {(e["path"], e["rule"]) for e in entries}


def run(root: Path = ROOT) -> list[str]:
    exempt = load_exemptions(root)
    findings: list[tuple[str, str, str]] = []
    ws = tomllib.loads((root / "Cargo.toml").read_text())
    members = set(ws.get("workspace", {}).get("members", []))
    findings += [("Cargo.toml", r, m) for r, m in check_manifest("Cargo.toml", ws, False)]
    for d in SOURCE_DIRS:
        base = root / d
        if not base.exists():
            continue
        for f in sorted(base.rglob("*")):
            if "target" in f.parts or not f.is_file():
                continue
            rel = f.relative_to(root).as_posix()
            if f.suffix == ".rs":
                findings += [(rel, r, m) for r, m in check_source(rel, f.read_text())]
            elif f.name == "Cargo.toml":
                member = f.parent.relative_to(root).as_posix() in members
                findings += [(rel, r, m) for r, m in check_manifest(rel, tomllib.loads(f.read_text()), member)]
    return [m for (p, r, m) in findings if (p, r) not in exempt]


def main() -> int:
    problems = run()
    for p in problems:
        print(f"FAIL: {p}", file=sys.stderr)
    if problems:
        return 1
    print("PASS: first-party lint policy (scope: contracts/ and crates/ sources and manifests; "
          "dependencies and macro expansions not covered)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
