"""Unit tests for scripts/check_lint_policy.py (first-party lint-policy guard)."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("check_lint_policy", ROOT / "scripts/check_lint_policy.py")
clp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(clp)

WS = '[workspace]\nmembers = ["contracts/c"]\n[workspace.lints.rust]\nunsafe_code = "deny"\n[workspace.lints.clippy]\nfloat_arithmetic = "deny"\n'
MEMBER = '[package]\nname = "c"\n[lints]\nworkspace = true\n'


def make_repo(files: dict) -> Path:
    d = Path(tempfile.mkdtemp())
    for rel, text in {"Cargo.toml": WS, "contracts/c/Cargo.toml": MEMBER, **files}.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
    return d


class Guard(unittest.TestCase):
    def test_current_repository_passes(self):
        self.assertEqual(clp.run(ROOT), [])

    def test_clean_source_passes(self):
        src = '#![no_std]\n// unsafe in a comment is fine\nconst S: &str = "unsafe";\n/* #[allow(unsafe_code)] */\n#![forbid(unsafe_code)]\n'
        self.assertEqual(clp.run(make_repo({"contracts/c/src/lib.rs": src})), [])

    def test_unsafe_keyword_detected(self):
        for src in ("fn f() { unsafe { core::hint::unreachable_unchecked() } }",
                    "unsafe fn g() {}", "unsafe impl Send for X {}"):
            with self.subTest(src=src):
                out = clp.run(make_repo({"contracts/c/src/lib.rs": src}))
                self.assertTrue(any("`unsafe`" in m for m in out), out)

    def test_weakening_attributes_detected(self):
        for attr in ("#[allow(unsafe_code)]", "#![allow(unsafe_code)]", "#[expect(unsafe_code)]",
                     "#[allow(clippy::float_arithmetic)]", "#[allow(dead_code, clippy::arithmetic_side_effects)]",
                     "#![warn(unsafe_code)]"):
            with self.subTest(attr=attr):
                out = clp.run(make_repo({"crates/x/src/lib.rs": attr + "\nfn f() {}"}))
                self.assertTrue(any("weakens policy" in m for m in out), out)

    def test_other_allows_are_fine(self):
        self.assertEqual(clp.run(make_repo({"contracts/c/src/lib.rs": "#[allow(dead_code)]\nfn f() {}"})), [])

    def test_manifest_weakening_and_missing_workspace_lints(self):
        bad_ws = WS.replace('unsafe_code = "deny"', 'unsafe_code = "allow"')
        out = clp.run(make_repo({"Cargo.toml": bad_ws}))
        self.assertTrue(any("unsafe_code = 'allow'" in m for m in out), out)
        out = clp.run(make_repo({"contracts/c/Cargo.toml": '[package]\nname = "c"\n'}))
        self.assertTrue(any("workspace = true" in m for m in out), out)
        out = clp.run(make_repo({"contracts/c/Cargo.toml": MEMBER + '[lints.clippy]\nfloat_arithmetic = { level = "warn" }\n'}))
        self.assertTrue(any("float_arithmetic" in m for m in out), out)

    def test_exemption_requires_adr(self):
        src = "#[allow(unsafe_code)]\nfn f() {}"
        d = make_repo({"contracts/c/src/lib.rs": src,
                       "docs/architecture/lint-exemptions.json": json.dumps([{"path": "contracts/c/src/lib.rs", "rule": "unsafe_code", "adr": "ADR-0099"}])})
        self.assertEqual(clp.run(d), [])
        (d / "docs/architecture/lint-exemptions.json").write_text(json.dumps([{"path": "contracts/c/src/lib.rs", "rule": "unsafe_code"}]))
        with self.assertRaises(SystemExit):
            clp.run(d)


if __name__ == "__main__":
    unittest.main()
