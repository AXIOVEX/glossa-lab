"""Spec 132: change gate, CI, contributor surface, licensing.

Fixture repositories are real temporary git repos; the gate is run as
a subprocess exactly as CI runs it.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GATE = ROOT / "tools/governance/check_change_gate.py"


def git(repo: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
        env={
            "PATH": "/usr/bin:/bin:/usr/local/bin",
            "HOME": str(repo),
            "GIT_AUTHOR_NAME": "Fixture",
            "GIT_AUTHOR_EMAIL": "fixture@example.invalid",
            "GIT_COMMITTER_NAME": "Fixture",
            "GIT_COMMITTER_EMAIL": "fixture@example.invalid",
        },
    ).stdout.strip()


def write(repo: Path, rel: str, text: str = "x\n") -> None:
    p = repo / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def bundle(repo: Path, name: str = "132-fixture", **over) -> None:
    claim = {
        "id": "C1",
        "text": "A claim.",
        "falsification_tests": ["One counterexample."],
        "source_ref": "spec.md",
    }
    claim.update(over)
    write(repo, f"specs/{name}/spec.md", "# Spec\n")
    write(repo, f"specs/{name}/test-cases.md", "TC-01\n")
    write(repo, f"specs/{name}/aee-claims.json", json.dumps({"claims": [claim]}))


def make_repo(tmp_path: Path) -> tuple[Path, str]:
    repo = tmp_path / "repo"
    repo.mkdir(parents=True)
    git(repo, "init", "-q", "-b", "main")
    write(repo, "README.md", "# Fixture\n")
    write(repo, "backend/app.py", "VALUE = 1\n")
    write(repo, "frontend/package-lock.json", "{}\n")
    write(repo, "specs/001-old/spec.md", "# Old\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "base")
    return repo, git(repo, "rev-parse", "HEAD")


def commit(repo: Path, msg: str = "change") -> str:
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", msg)
    return git(repo, "rev-parse", "HEAD")


def gate(repo: Path, base: str, head: str = "HEAD") -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(GATE), "--root", str(repo), "--base", base,
         "--head", head],
        capture_output=True,
        text=True,
    )


def test_code_plus_spec_passes(tmp_path):
    repo, base = make_repo(tmp_path)
    write(repo, "backend/app.py", "VALUE = 2\n")
    bundle(repo)
    commit(repo)
    assert gate(repo, base).returncode == 0


def test_code_alone_fails(tmp_path):
    repo, base = make_repo(tmp_path)
    write(repo, "backend/app.py", "VALUE = 2\n")
    commit(repo)
    result = gate(repo, base)
    assert result.returncode == 1 and "no valid governing" in result.stdout


def test_missing_falsifier_fails(tmp_path):
    repo, base = make_repo(tmp_path)
    write(repo, "backend/app.py", "VALUE = 2\n")
    bundle(repo, falsification_tests=[])
    commit(repo)
    assert "falsification_tests" in gate(repo, base).stdout
    assert gate(repo, base).returncode == 1


def test_bad_source_refs_fail(tmp_path):
    for ref in ("nope.md", "/etc/passwd", "../../../etc/passwd"):
        repo, base = make_repo(tmp_path / ref.replace("/", "_"))
        bundle(repo, source_ref=ref)
        commit(repo)
        assert gate(repo, base).returncode == 1, ref


def test_research_and_workflow_alone_fail(tmp_path):
    for rel in ("research/x.md", ".github/workflows/ci.yml", "data/x.json",
                "docs/governance/rules.md", "CONTRIBUTING.md", ".gitignore"):
        repo, base = make_repo(tmp_path / rel.replace("/", "_"))
        write(repo, rel)
        commit(repo)
        assert gate(repo, base).returncode == 1, rel


def test_docs_only_passes_and_mixed_fails(tmp_path):
    repo, base = make_repo(tmp_path)
    write(repo, "docs/guide.md")
    write(repo, "README.md", "# Fixture 2\n")
    commit(repo)
    assert gate(repo, base).returncode == 0
    write(repo, "backend/app.py", "VALUE = 2\n")
    commit(repo)
    assert gate(repo, base).returncode == 1


def test_invited_contribution_passes(tmp_path):
    # Contributor research commit, then the maintainer adds the bundle.
    repo, base = make_repo(tmp_path)
    write(repo, "research/contributed.md")
    commit(repo, "contributor")
    bundle(repo)
    commit(repo, "maintainer registers spec")
    assert gate(repo, base).returncode == 0


def test_lockfile_only_and_manifest(tmp_path):
    repo, base = make_repo(tmp_path)
    write(repo, "frontend/package-lock.json", '{"v": 2}\n')
    commit(repo)
    assert gate(repo, base).returncode == 0
    write(repo, "frontend/package.json", "{}\n")
    commit(repo)
    assert gate(repo, base).returncode == 1


def test_deletion_and_rename_away_count(tmp_path):
    repo, base = make_repo(tmp_path)
    (repo / "backend/app.py").unlink()
    commit(repo)
    assert gate(repo, base).returncode == 1
    repo2, base2 = make_repo(tmp_path / "r")
    (repo2 / "docs").mkdir()
    git(repo2, "mv", "backend/app.py", "docs/app.md")
    commit(repo2)
    assert gate(repo2, base2).returncode == 1


def test_broken_bundle_not_laundered_and_old_records(tmp_path):
    repo, base = make_repo(tmp_path)
    bundle(repo)
    bundle(repo, "133-broken", falsification_tests=[])
    commit(repo)
    assert gate(repo, base).returncode == 1
    repo2, base2 = make_repo(tmp_path / "r")
    write(repo2, "specs/001-old/records/note.md")
    bundle(repo2)
    commit(repo2)
    assert gate(repo2, base2).returncode == 0


def test_merge_simulation(tmp_path):
    repo, base = make_repo(tmp_path)
    git(repo, "checkout", "-qb", "a")
    bundle(repo, "132-a")
    write(repo, "backend/a.py")
    commit(repo, "a")
    git(repo, "checkout", "-q", "main")
    git(repo, "checkout", "-qb", "b")
    bundle(repo, "133-b")
    write(repo, "backend/b.py")
    commit(repo, "b")
    git(repo, "merge", "-q", "--no-edit", "a")
    # Gate over the pre-merge base sees both bundles; ledger/AEE
    # regeneration after a real merge is the ledger gate's job.
    assert gate(repo, base).returncode == 0
    # A same-file conflict is a git conflict, never a gate pass.
    git(repo, "checkout", "-qb", "c", base)
    write(repo, "backend/app.py", "VALUE = 3\n")
    commit(repo, "c")
    git(repo, "checkout", "-qb", "d", base)
    write(repo, "backend/app.py", "VALUE = 4\n")
    commit(repo, "d")
    conflict = subprocess.run(
        ["git", "-C", str(repo), "merge", "--no-edit", "c"],
        capture_output=True, text=True,
        env={"PATH": "/usr/bin:/bin", "HOME": str(repo),
             "GIT_AUTHOR_NAME": "F", "GIT_AUTHOR_EMAIL": "f@example.invalid",
             "GIT_COMMITTER_NAME": "F", "GIT_COMMITTER_EMAIL": "f@example.invalid"},
    )
    assert conflict.returncode != 0


def test_this_repo_ci_and_contributor_surface():
    ci = (ROOT / ".github/workflows/ci.yml").read_text()
    assert "permissions:\n  contents: read" in ci
    assert "governance-gate:" in ci and "check_change_gate.py" in ci
    assert "pull_request_target" not in ci
    assert "secrets." not in ci
    assert ci.count("persist-credentials: false") == ci.count("actions/checkout@")
    for false_green in (
        'pip install -e ".[dev]" ||',
        "pip install pypdf 2>/dev/null || true",
        "indus_intake.py --status || true",
        "indus_claims.py || true",
    ):
        assert false_green not in ci
    assert (ROOT / ".github/CODEOWNERS").read_text().strip().endswith("@tbitcs")
    template = (ROOT / ".github/PULL_REQUEST_TEMPLATE.md").read_text()
    assert "TEST_SPEC" not in template
    for needle in ("Governing spec", "Provenance", "AI assistance",
                   "sealed", "Licensing", "Tests run"):
        assert needle.lower() in template.lower()
    contributing = (ROOT / "CONTRIBUTING.md").read_text()
    assert "from `develop`" not in contributing
    for needle in ("main", "maintainer registers", "AI", "sealed",
                   "no DCO", "Apache-2.0", "billing"):
        assert needle.lower() in contributing.lower()


def test_licensing_files_and_non_retroactivity():
    def sha(rel):
        return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()

    assert sha("LICENSE") == (
        "cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30"
    )
    assert sha("LICENSES/CC0-1.0.txt") == (
        "a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499"
    )
    mit = (ROOT / "LICENSES/MIT-prior-versions.txt").read_text()
    assert mit.startswith("MIT License\n\nCopyright (c) 2026 BitConcepts LLC")
    licensing = (ROOT / "LICENSING.md").read_text()
    notice = (ROOT / "NOTICE").read_text()
    for needle in ("going forward", "remain under MIT", "CC BY 4.0", "CC0",
                   "third-party", "sealed", "Axiovex", "no registered"):
        assert needle.lower() in (licensing + notice).lower()
    assert "retroactively relicensed" in licensing
    # Vendored third-party licenses untouched.
    assert "ElectroHire Inc." in (ROOT / ".specify/extensions/aee/LICENSE").read_text()
    assert "MIT License" in (ROOT / ".specify/extensions/evaluator/LICENSE").read_text()


def test_playwright_harness_uses_configured_backend():
    for rel in (
        "frontend/e2e/dashboard-actions.spec.ts",
        "frontend/e2e/projects-goals.spec.ts",
        "frontend/playwright.backend.config.ts",
        "frontend/tests/test_phase_advance.py",
    ):
        text = (ROOT / rel).read_text()
        assert "PLAYWRIGHT_BACKEND_URL" in text, rel
        assert "= \"http://localhost:8001\"" not in text, rel
        assert "baseURL: \"http://localhost:8001\"" not in text, rel
