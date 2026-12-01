"""Unit tests for scripts/validate_milestone_evidence.py."""
import copy
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("vme", ROOT / "scripts/validate_milestone_evidence.py")
vme = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(vme)

SHA_A = "a" * 40
SHA_B = "b" * 40
RUN = {"workflow": "ci", "run_id": 1, "url": "https://github.com/o/r/actions/runs/1", "head_sha": SHA_A, "conclusion": "success"}
TX = "c" * 64
CONTRACT = "C" + "A" * 55


class Repo:
    """Temporary copy of planning/ and the four manifests."""

    def __init__(self):
        self.d = Path(tempfile.mkdtemp())
        shutil.copytree(ROOT / "planning", self.d / "planning")
        for w in (1, 2, 3, 4):
            m = json.loads((ROOT / f"reviews/W{w}/manifest.json").read_text())
            for dl in m["deliverables"]:
                refs = [ev["path"] for ev in dl["evidence"]]
                if dl.get("ratification_ref"):
                    refs.append(dl["ratification_ref"])
                for rel in refs:
                    dst = self.d / rel
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(ROOT / rel, dst)
            self.write_manifest(w, m)
        (self.d / "ev.log").write_text("evidence\n")
        self.ev = {"path": "ev.log", "sha256": hashlib.sha256(b"evidence\n").hexdigest()}

    def manifest(self, w):
        return json.loads((self.d / f"reviews/W{w}/manifest.json").read_text())

    def write_manifest(self, w, m):
        p = self.d / f"reviews/W{w}/manifest.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(m))

    def set_issue_status(self, iid, status):
        p = self.d / "planning/issues.json"
        issues = json.loads(p.read_text())
        for x in issues:
            if x["id"] == iid:
                x["status"] = status
        p.write_text(json.dumps(issues))

    def state(self, **kw):
        p = self.d / "planning/state.json"
        s = json.loads(p.read_text())
        s.update(kw)
        p.write_text(json.dumps(s))

    def errors(self):
        return vme.validate(self.d, check_git=False)


def accept(repo, w, idx, iid, testnet=False):
    """Mark a deliverable technically accepted with complete evidence."""
    repo.set_issue_status(iid, "TECHNICALLY_ACCEPTED")
    m = repo.manifest(w)
    d = m["deliverables"][idx]
    d.update(status="TECHNICALLY_ACCEPTED", commits=[SHA_A], ci_runs=[dict(RUN)], evidence=[dict(repo.ev)])
    if testnet:
        m["contracts"].append({"network": "testnet", "contract_id": CONTRACT, "deliverables": [d["id"]]})
        m["transactions"].append({"network": "testnet", "hash": TX, "deliverables": [d["id"]]})
    repo.write_manifest(w, m)
    return m


class RealRepository(unittest.TestCase):
    def test_current_manifests_pass_with_git_checks(self):
        self.assertEqual(vme.validate(ROOT, check_git=True), [])

    def test_validator_never_writes(self):
        before = {p: p.read_bytes() for p in ROOT.glob("reviews/W*/manifest.json")}
        before[ROOT / "planning/state.json"] = (ROOT / "planning/state.json").read_bytes()
        vme.validate(ROOT, check_git=True)
        for p, b in before.items():
            self.assertEqual(p.read_bytes(), b)


class Rules(unittest.TestCase):
    def setUp(self):
        self.r = Repo()
        self.assertEqual(self.r.errors(), [])

    def assertFails(self, needle):
        errs = self.r.errors()
        self.assertTrue(any(needle in e for e in errs), f"{needle!r} not in {errs}")

    def test_planned_milestone_does_not_require_testnet(self):
        m = self.r.manifest(2)
        self.assertEqual(m["status"], "PLANNED")
        self.assertTrue(any(d["requires_testnet"] for d in m["deliverables"]))
        self.assertEqual(self.r.errors(), [])

    def test_technically_accepted_with_complete_evidence_passes(self):
        accept(self.r, 1, 2, "CRA-002")
        self.assertEqual(self.r.errors(), [])

    def test_accepted_without_evidence_fails(self):
        m = accept(self.r, 1, 2, "CRA-002")
        m["deliverables"][2]["evidence"] = []
        self.r.write_manifest(1, m)
        self.assertFails("requires at least one evidence")

    def test_evidence_hash_mismatch_and_missing_path(self):
        m = accept(self.r, 1, 2, "CRA-002")
        m["deliverables"][2]["evidence"] = [{"path": "ev.log", "sha256": "0" * 64}]
        self.r.write_manifest(1, m)
        self.assertFails("sha256 mismatch")
        m["deliverables"][2]["evidence"] = [{"path": "nope.log", "sha256": "0" * 64}]
        self.r.write_manifest(1, m)
        self.assertFails("does not exist")
        m["deliverables"][2]["evidence"] = [{"path": "../outside.log", "sha256": "0" * 64}]
        self.r.write_manifest(1, m)
        self.assertFails("inside the repository")

    def test_ci_requirements(self):
        m = accept(self.r, 1, 2, "CRA-002")
        m["deliverables"][2]["ci_runs"][0]["conclusion"] = "failure"
        self.r.write_manifest(1, m)
        self.assertFails("conclusion 'success'")
        m["deliverables"][2]["ci_runs"][0].update(conclusion="success", head_sha=SHA_B)
        self.r.write_manifest(1, m)
        self.assertFails("head_sha must be one of the deliverable commits")
        m["deliverables"][2]["ci_runs"] = []
        self.r.write_manifest(1, m)
        self.assertFails("requires CI runs")

    def test_testnet_requirement_when_complete(self):
        # CRA-004 requires Testnet evidence.
        accept(self.r, 1, 4, "CRA-004")
        self.assertFails("testnet contract id")
        self.assertFails("testnet transaction hash")
        accept(self.r, 1, 4, "CRA-004", testnet=True)
        self.assertEqual(self.r.errors(), [])

    def test_status_must_match_planning(self):
        m = self.r.manifest(1)
        m["deliverables"][1]["status"] = "IN_PROGRESS"
        self.r.write_manifest(1, m)
        self.assertFails("differs from planning/issues.json")

    def test_issue_mapping(self):
        m = self.r.manifest(1)
        m["deliverables"][1]["issues"] = ["CRA-006"]
        self.r.write_manifest(1, m)
        self.assertFails("belongs to W2")
        self.assertFails("issues mapped")
        m["deliverables"][1]["issues"] = ["CRA-999"]
        self.r.write_manifest(1, m)
        self.assertFails("unknown issue")

    def test_deliverable_id_and_kind(self):
        m = self.r.manifest(4)
        m["deliverables"][0]["id"] = "W3-D01"
        self.r.write_manifest(4, m)
        self.assertFails("must match W4-Dnn")
        m = self.r.manifest(4)
        exp = next(d for d in m["deliverables"] if d["issues"] == ["CRA-023"])
        self.assertEqual(exp["kind"], "EXPERIMENTAL")
        exp["kind"] = "MANDATORY"
        self.r.write_manifest(4, m)
        self.assertFails("requires kind EXPERIMENTAL")

    def test_commit_format(self):
        m = accept(self.r, 1, 2, "CRA-002")
        m["deliverables"][2]["commits"] = ["abc123"]
        self.r.write_manifest(1, m)
        self.assertFails("not a full 40-hex SHA")

    def test_commit_existence_checked_with_git(self):
        errs = vme.validate(ROOT, check_git=True)
        self.assertEqual(errs, [])
        ctx = vme.Ctx(ROOT, True)
        vme.check_commit(ctx, "x", "f" * 40)
        self.assertTrue(any("does not exist" in e for e in ctx.errors))

    def test_not_started_cannot_claim_evidence(self):
        m = self.r.manifest(2)
        m["deliverables"][0]["evidence"] = [dict(self.r.ev)]
        self.r.write_manifest(2, m)
        self.assertFails("must not claim commits")

    def test_planned_milestone_with_started_deliverable(self):
        self.r.set_issue_status("CRA-006", "IN_PROGRESS")
        m = self.r.manifest(2)
        m["deliverables"][0]["status"] = "IN_PROGRESS"
        self.r.write_manifest(2, m)
        self.assertFails("PLANNED milestone cannot contain started deliverables")

    def test_technically_complete_milestone_requirements(self):
        m = self.r.manifest(1)
        m["status"] = "TECHNICALLY_COMPLETE"
        self.r.write_manifest(1, m)
        self.assertFails("every MANDATORY deliverable")
        self.assertFails("requires candidate_commit")

    def test_internal_engineering_scope(self):
        self.r.set_issue_status("CRA-002", "TECHNICALLY_ACCEPTED")
        m = self.r.manifest(1)
        d = m["deliverables"][2]
        d.update(status="TECHNICALLY_ACCEPTED", evidence=[dict(self.r.ev)], evidence_scope="INTERNAL_ENGINEERING")
        self.r.write_manifest(1, m)
        self.assertFails("requires internal_evidence_ref")
        d["internal_evidence_ref"] = "ev.log"
        self.r.write_manifest(1, m)
        self.assertEqual(self.r.errors(), [])
        d.update(commits=[SHA_A], ci_runs=[dict(RUN)])
        self.r.write_manifest(1, m)
        self.assertFails("must not cite commits or CI runs")

    def test_internal_scope_still_requires_testnet_and_evidence(self):
        self.r.set_issue_status("CRA-004", "TECHNICALLY_ACCEPTED")
        m = self.r.manifest(1)
        d = m["deliverables"][4]
        d.update(status="TECHNICALLY_ACCEPTED", evidence_scope="INTERNAL_ENGINEERING", internal_evidence_ref="ev.log")
        self.r.write_manifest(1, m)
        self.assertFails("requires at least one evidence entry")
        self.assertFails("requires_testnet")

    def test_unknown_evidence_scope(self):
        m = self.r.manifest(1)
        m["deliverables"][1]["evidence_scope"] = "SOMEWHERE"
        self.r.write_manifest(1, m)
        self.assertFails("evidence_scope 'SOMEWHERE' invalid")

    def test_done_requires_ratification_ref(self):
        m = accept(self.r, 1, 2, "CRA-002")
        self.r.set_issue_status("CRA-002", "DONE")
        m["deliverables"][2]["status"] = "DONE"
        self.r.write_manifest(1, m)
        self.assertFails("requires ratification_ref")
        m["deliverables"][2]["ratification_ref"] = "ev.log"
        self.r.write_manifest(1, m)
        self.assertEqual(self.r.errors(), [])

    def test_external_review_requires_human_reference(self):
        m = self.r.manifest(1)
        m["chapter_status"] = "CHAPTER_CONFIRMED"
        self.r.write_manifest(1, m)
        self.assertFails("requires a human-recorded feedback_ref")
        self.assertFails("CHAPTER_CONFIRMED requires a TECHNICALLY_COMPLETE milestone")
        m = self.r.manifest(1)
        m["chapter_status"] = "NOT_STARTED"
        m["sdf_status"] = "APPROVED"
        self.r.write_manifest(1, m)
        self.assertFails("sdf_evidence_ref")

    def test_pre_award_and_funded_separation(self):
        m = self.r.manifest(1)
        m["deliverables"][1]["funding_phase"] = "FUNDED"
        self.r.write_manifest(1, m)
        self.assertFails("FUNDED work cannot be declared")
        self.r.state(award_status="FUNDED", funded_baseline_commit=None)
        self.assertFails("requires planning/state.json funded_baseline_commit")

    def test_funded_commit_ancestry_with_git(self):
        # Self-contained history in the temporary repository: c1 is an ancestor of c2.
        def git(*a):
            env = {"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid", "GIT_COMMITTER_NAME": "t",
                   "GIT_COMMITTER_EMAIL": "t@example.invalid", "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1",
                   "PATH": os.environ.get("PATH", "")}
            return subprocess.run(["git", *a], cwd=self.r.d, env=env, check=True, capture_output=True, text=True).stdout.strip()
        git("init", "-q")
        git("commit", "-q", "--allow-empty", "-m", "c1")
        c1 = git("rev-parse", "HEAD")
        git("commit", "-q", "--allow-empty", "-m", "c2")
        c2 = git("rev-parse", "HEAD")
        ctx = vme.Ctx(self.r.d, True)
        self.assertTrue(ctx.is_ancestor(c1, c2))
        self.assertFalse(ctx.is_ancestor(c2, c1))


if __name__ == "__main__":
    unittest.main()
