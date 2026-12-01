"""Milestone evidence validator. Read-only.

Validates reviews/W{1..4}/manifest.json against planning/issues.json and planning/state.json.
A PASS means the manifests are internally consistent and their declared evidence exists with the
declared hashes. It NEVER represents Chapter Lead acceptance or SDF approval; those states can
only be recorded by a human with a referenced evidence file, and this tool never writes them.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
WEEKS = (1, 2, 3, 4)

MILESTONE_STATUS = {"PLANNED", "IN_PROGRESS", "TECHNICALLY_COMPLETE"}
DELIVERABLE_STATUS = {"NOT_STARTED", "PLANNED", "IN_PROGRESS", "READY_FOR_REVIEW", "TECHNICALLY_ACCEPTED", "DONE"}
NEEDS_EVIDENCE = {"READY_FOR_REVIEW", "TECHNICALLY_ACCEPTED", "DONE"}
TECHNICALLY_COMPLETE = {"TECHNICALLY_ACCEPTED", "DONE"}
NOT_BEGUN = {"NOT_STARTED", "PLANNED"}
CHAPTER_STATUS = {"NOT_STARTED", "SUBMITTED", "FEEDBACK_RECEIVED", "CHAPTER_CONFIRMED"}
SDF_STATUS = {"NOT_CONFIRMED", "APPROVED"}
FUNDING = {"PRE_AWARD", "FUNDED"}
KINDS = {"MANDATORY", "EXPERIMENTAL"}
# Where a deliverable's evidence lives. INTERNAL_ENGINEERING: produced in a separate private
# engineering repository; its commit IDs and CI runs are not resolvable here and must not be
# cited, and a public summary (internal_evidence_ref) must state that provenance.
EVIDENCE_SCOPES = {"PUBLIC", "INTERNAL_ENGINEERING"}

SHA_RE = re.compile(r"^[0-9a-f]{40}$")
HASH_RE = re.compile(r"^[0-9a-f]{64}$")
CONTRACT_RE = re.compile(r"^C[A-Z2-7]{55}$")
DELIV_RE = re.compile(r"^W([1-4])-D(\d{2})$")
RUN_URL_RE = re.compile(r"^https://github\.com/[^/]+/[^/]+/actions/runs/(\d+)$")


class Ctx:
    def __init__(self, root: Path, check_git: bool):
        self.root, self.check_git = root, check_git
        self.issues = {x["id"]: x for x in json.loads((root / "planning/issues.json").read_text())}
        self.state = json.loads((root / "planning/state.json").read_text())
        self.errors: list[str] = []

    def err(self, where: str, msg: str) -> None:
        self.errors.append(f"{where}: {msg}")

    def commit_exists(self, sha: str) -> bool:
        r = subprocess.run(["git", "cat-file", "-e", f"{sha}^{{commit}}"], cwd=self.root, capture_output=True)
        return r.returncode == 0

    def is_ancestor(self, a: str, b: str) -> bool:
        r = subprocess.run(["git", "merge-base", "--is-ancestor", a, b], cwd=self.root, capture_output=True)
        return r.returncode == 0


def check_ref_path(ctx: Ctx, where: str, rel) -> bool:
    if not isinstance(rel, str) or not rel:
        ctx.err(where, "path must be a non-empty string")
        return False
    p = PurePosixPath(rel)
    if p.is_absolute() or ".." in p.parts:
        ctx.err(where, f"path {rel!r} must be relative and inside the repository")
        return False
    if not (ctx.root / rel).is_file():
        ctx.err(where, f"path {rel!r} does not exist")
        return False
    return True


def check_commit(ctx: Ctx, where: str, sha) -> None:
    if not isinstance(sha, str) or not SHA_RE.fullmatch(sha):
        ctx.err(where, f"commit {sha!r} is not a full 40-hex SHA")
    elif ctx.check_git and not ctx.commit_exists(sha):
        ctx.err(where, f"commit {sha} does not exist in the repository")


def check_deliverable(ctx: Ctx, week: int, d: dict, manifest: dict) -> None:
    did = d.get("id", "?")
    w = f"W{week}/{did}"
    m = DELIV_RE.fullmatch(str(did))
    if not m or int(m.group(1)) != week:
        ctx.err(w, f"deliverable id must match W{week}-Dnn")
    for key in ("title", "issues", "kind", "status", "funding_phase", "requires_testnet", "commits", "ci_runs", "evidence"):
        if key not in d:
            ctx.err(w, f"missing field {key!r}")
            return
    if d["kind"] not in KINDS:
        ctx.err(w, f"kind {d['kind']!r} invalid")
    if d["status"] not in DELIVERABLE_STATUS:
        ctx.err(w, f"status {d['status']!r} invalid")
    if d["funding_phase"] not in FUNDING:
        ctx.err(w, f"funding_phase {d['funding_phase']!r} invalid")

    # Issue mapping and consistency with planning/issues.json (single source of truth).
    if not isinstance(d["issues"], list) or not d["issues"]:
        ctx.err(w, "issues must be a non-empty list")
    for iid in d["issues"]:
        issue = ctx.issues.get(iid)
        if issue is None:
            ctx.err(w, f"unknown issue {iid}")
            continue
        if issue["week"] != week:
            ctx.err(w, f"{iid} belongs to W{issue['week']}, not W{week}")
        if issue.get("status") != d["status"]:
            ctx.err(w, f"status {d['status']!r} differs from planning/issues.json {iid}={issue.get('status')!r}")
        expected_kind = "EXPERIMENTAL" if issue.get("priority") == "P2" else "MANDATORY"
        if d["kind"] != expected_kind:
            ctx.err(w, f"{iid} priority {issue.get('priority')} requires kind {expected_kind}")

    for i, sha in enumerate(d["commits"]):
        check_commit(ctx, f"{w}/commits[{i}]", sha)
    for i, run in enumerate(d["ci_runs"]):
        rw = f"{w}/ci_runs[{i}]"
        for key in ("workflow", "run_id", "url", "head_sha", "conclusion"):
            if key not in run:
                ctx.err(rw, f"missing field {key!r}")
                break
        else:
            mu = RUN_URL_RE.fullmatch(str(run["url"]))
            if not mu or int(mu.group(1)) != run["run_id"]:
                ctx.err(rw, "url must be a GitHub Actions run URL matching run_id")
            if run["head_sha"] not in d["commits"]:
                ctx.err(rw, "head_sha must be one of the deliverable commits")
    for i, ev in enumerate(d["evidence"]):
        ew = f"{w}/evidence[{i}]"
        if check_ref_path(ctx, ew, ev.get("path")):
            digest = ev.get("sha256")
            if not isinstance(digest, str) or not HASH_RE.fullmatch(digest):
                ctx.err(ew, "sha256 is required (64 lowercase hex)")
            else:
                actual = hashlib.sha256((ctx.root / ev["path"]).read_bytes()).hexdigest()
                if actual != digest:
                    ctx.err(ew, f"sha256 mismatch for {ev['path']}: declared {digest[:12]}…, actual {actual[:12]}…")

    st = d["status"]
    scope = d.get("evidence_scope", "PUBLIC")
    if scope not in EVIDENCE_SCOPES:
        ctx.err(w, f"evidence_scope {scope!r} invalid")
    internal = scope == "INTERNAL_ENGINEERING"
    if internal:
        if d["commits"] or d["ci_runs"]:
            ctx.err(w, "INTERNAL_ENGINEERING evidence must not cite commits or CI runs (not resolvable in this repository)")
        if not (d.get("internal_evidence_ref") and check_ref_path(ctx, f"{w}/internal_evidence_ref", d["internal_evidence_ref"])):
            ctx.err(w, "INTERNAL_ENGINEERING evidence requires internal_evidence_ref to a summary stating its provenance")
    if st in NOT_BEGUN and (d["commits"] or d["ci_runs"] or d["evidence"]):
        ctx.err(w, f"status {st} must not claim commits, CI runs or evidence")
    if st in NEEDS_EVIDENCE and not d["evidence"]:
        ctx.err(w, f"status {st} requires at least one evidence entry")
    if st in TECHNICALLY_COMPLETE and not internal:
        if not d["commits"]:
            ctx.err(w, f"status {st} requires at least one commit")
        runs = d["ci_runs"]
        if not runs or any(r.get("conclusion") != "success" for r in runs):
            ctx.err(w, f"status {st} requires CI runs, all with conclusion 'success'")
    if st in TECHNICALLY_COMPLETE:
        if d["requires_testnet"]:
            contracts = [c for c in manifest.get("contracts", []) if did in c.get("deliverables", [])]
            txs = [t for t in manifest.get("transactions", []) if did in t.get("deliverables", [])]
            if not any(c.get("network") == "testnet" and CONTRACT_RE.fullmatch(str(c.get("contract_id", ""))) for c in contracts):
                ctx.err(w, "requires_testnet: needs a testnet contract id (C…, 56 chars) linked to this deliverable")
            if not any(t.get("network") == "testnet" and HASH_RE.fullmatch(str(t.get("hash", ""))) for t in txs):
                ctx.err(w, "requires_testnet: needs a testnet transaction hash (64 hex) linked to this deliverable")
    if st == "DONE" and not (d.get("ratification_ref") and check_ref_path(ctx, f"{w}/ratification_ref", d["ratification_ref"])):
        ctx.err(w, "status DONE requires ratification_ref to a human administrative-closure record")


def check_manifest(ctx: Ctx, week: int, manifest: dict) -> None:
    w = f"W{week}"
    if manifest.get("schema_version") != 1:
        ctx.err(w, "schema_version must be 1")
    if manifest.get("week") != week or manifest.get("milestone") != w:
        ctx.err(w, "week/milestone fields do not match the directory")
    for key, allowed in (("status", MILESTONE_STATUS), ("funding_phase", FUNDING),
                         ("chapter_status", CHAPTER_STATUS), ("sdf_status", SDF_STATUS)):
        if manifest.get(key) not in allowed:
            ctx.err(w, f"{key} {manifest.get(key)!r} invalid")
    for key in ("contracts", "transactions", "deliverables"):
        if not isinstance(manifest.get(key), list):
            ctx.err(w, f"{key} must be a list")
            return
    if manifest.get("candidate_commit") is not None:
        check_commit(ctx, f"{w}/candidate_commit", manifest["candidate_commit"])

    ids = [d.get("id") for d in manifest["deliverables"]]
    if len(ids) != len(set(ids)):
        ctx.err(w, "duplicate deliverable ids")
    mapped = [i for d in manifest["deliverables"] for i in d.get("issues", [])]
    expected = sorted(i for i, x in ctx.issues.items() if x["week"] == week)
    if sorted(mapped) != expected:
        ctx.err(w, f"issues mapped {sorted(mapped)} != planning issues for {w} {expected}")
    for d in manifest["deliverables"]:
        check_deliverable(ctx, week, d, manifest)

    for i, c in enumerate(manifest["contracts"]):
        if c.get("network") not in ("testnet",) or not CONTRACT_RE.fullmatch(str(c.get("contract_id", ""))):
            ctx.err(f"{w}/contracts[{i}]", "contract entries need network 'testnet' and a valid contract_id")
    for i, t in enumerate(manifest["transactions"]):
        if t.get("network") not in ("testnet",) or not HASH_RE.fullmatch(str(t.get("hash", ""))):
            ctx.err(f"{w}/transactions[{i}]", "transaction entries need network 'testnet' and a 64-hex hash")

    status = manifest.get("status")
    dstat = [d.get("status") for d in manifest["deliverables"]]
    if status == "PLANNED" and any(s not in NOT_BEGUN for s in dstat):
        ctx.err(w, "PLANNED milestone cannot contain started deliverables")
    if status == "TECHNICALLY_COMPLETE":
        if any(d.get("kind") == "MANDATORY" and d.get("status") not in TECHNICALLY_COMPLETE for d in manifest["deliverables"]):
            ctx.err(w, "TECHNICALLY_COMPLETE requires every MANDATORY deliverable to be TECHNICALLY_ACCEPTED or DONE")
        if not manifest.get("candidate_commit"):
            ctx.err(w, "TECHNICALLY_COMPLETE requires candidate_commit")

    ext = manifest.get("external_review") or {}
    if manifest.get("chapter_status") in ("FEEDBACK_RECEIVED", "CHAPTER_CONFIRMED"):
        if not check_ref_path(ctx, f"{w}/external_review.feedback_ref", ext.get("feedback_ref")):
            ctx.err(w, f"chapter_status {manifest['chapter_status']} requires a human-recorded feedback_ref")
    if manifest.get("chapter_status") == "CHAPTER_CONFIRMED" and status != "TECHNICALLY_COMPLETE":
        ctx.err(w, "CHAPTER_CONFIRMED requires a TECHNICALLY_COMPLETE milestone")
    if manifest.get("sdf_status") == "APPROVED":
        check_ref_path(ctx, f"{w}/external_review.sdf_evidence_ref", ext.get("sdf_evidence_ref"))

    # Separation of pre-award and funded work.
    award = ctx.state.get("award_status")
    phases = {manifest.get("funding_phase")} | {d.get("funding_phase") for d in manifest["deliverables"]}
    if award == "PRE_AWARD" and "FUNDED" in phases:
        ctx.err(w, "FUNDED work cannot be declared while planning/state.json award_status is PRE_AWARD")
    if award != "PRE_AWARD":
        base = ctx.state.get("funded_baseline_commit")
        if not base or not SHA_RE.fullmatch(str(base)):
            ctx.err(w, "funded state requires planning/state.json funded_baseline_commit")
        elif ctx.check_git:
            for d in manifest["deliverables"]:
                for sha in d.get("commits", []):
                    pre = ctx.is_ancestor(sha, base)
                    if d.get("funding_phase") == "FUNDED" and pre:
                        ctx.err(f"{w}/{d.get('id')}", f"FUNDED deliverable cites pre-award commit {sha[:12]}")
                    if d.get("funding_phase") == "PRE_AWARD" and not pre:
                        ctx.err(f"{w}/{d.get('id')}", f"PRE_AWARD deliverable cites post-baseline commit {sha[:12]}")


def validate(root: Path = ROOT, check_git: bool = True) -> list[str]:
    ctx = Ctx(root, check_git)
    for week in WEEKS:
        path = root / f"reviews/W{week}/manifest.json"
        try:
            manifest = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError) as e:
            ctx.err(f"W{week}", f"cannot read manifest: {e}")
            continue
        check_manifest(ctx, week, manifest)
    return ctx.errors


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    check_git = "--no-git" not in argv and (ROOT / ".git").exists()
    errors = validate(ROOT, check_git)
    for e in errors:
        print(f"FAIL: {e}", file=sys.stderr)
    if errors:
        return 1
    print("PASS: milestone manifests consistent (structure, issue mapping, evidence hashes, status rules"
          f"{', commit existence' if check_git else ''}). This is NOT Chapter Review acceptance or SDF approval.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
