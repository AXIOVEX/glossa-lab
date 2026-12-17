"""Spec 132 TC-132-17: no gitlinks in the tree, provenance preserved.

Hosted CI run 50061406926 failed in every acquired job at checkout:
``actions/checkout`` with ``persist-credentials: false`` runs
``git submodule foreach --recursive`` while removing its auth header,
and three orphan gitlinks (mode 160000, no ``.gitmodules``) made that
fatal. The fix removes all three gitlinks, gitignores the three local
placed paths, and preserves every upstream URL, pin, and licensing
caveat in the Spec 132 amendment record. No submodule is registered:
one upstream carries no license, one is recorded in this program as
proprietary and not redistributed, and one is reference use only.

This test forbids every mode-160000 entry, not only the three removed
ones. A future legitimate submodule therefore needs a spec amendment
that updates this test in the same change, with its license recorded.

In a git checkout (local and hosted CI alike) the index is read with
``git ls-files -s``. An exported tree without ``.git`` has no index to
check, so that one leg skips there; the .gitignore and record legs
still run.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
RECORD = ROOT / "specs/132-contribution-ci-governance/records/gitlink-ci-fix-2026-12-17.md"

# Local placed path -> (upstream, pin removed from the tree)
REMOVED = {
    "external/decipher-ivc": (
        "https://github.com/Sukii/decipher-ivc",
        "5e7402a2cff08747e8fed4390ec777a1bb54c847",
    ),
    "reports/holdat-indus": (
        "https://github.com/holdatllc/Indus-scripts-deciphering",
        "c135f4f11e03e86055638a4e75835ce793986042",
    ),
    "reports/jambu-dedr": (
        "https://github.com/moli-mandala/data",
        "d5050e5a9671012df416e9c474c75aba41c07f8c",
    ),
}


def _git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(ROOT), *args], capture_output=True, text=True
    )


def test_no_gitlink_entries_in_index():
    if _git("rev-parse", "--git-dir").returncode != 0:
        pytest.skip("no .git here (exported tree); there is no index to check")
    listed = _git("ls-files", "-s")
    assert listed.returncode == 0, listed.stderr
    gitlinks = [
        line for line in listed.stdout.splitlines() if line.startswith("160000 ")
    ]
    assert gitlinks == [], (
        "mode-160000 gitlink entries break hosted checkout auth removal "
        f"(Spec 132 TC-132-17): {gitlinks}"
    )
    tracked = {line.split("\t", 1)[1] for line in listed.stdout.splitlines() if "\t" in line}
    for path in REMOVED:
        assert path not in tracked, path
        assert not any(name.startswith(path + "/") for name in tracked), path


def test_placed_paths_are_gitignored():
    lines = {
        line.strip()
        for line in (ROOT / ".gitignore").read_text().splitlines()
        if line.strip() and not line.strip().startswith("#")
    }
    for path in REMOVED:
        assert f"/{path}/" in lines, path
    if _git("rev-parse", "--git-dir").returncode == 0:
        for path in REMOVED:
            # A probe name only; nothing is created. check-ignore answers
            # from the ignore rules, so placed local content stays untracked.
            probe = _git("check-ignore", "-q", f"{path}/placed-probe-file")
            assert probe.returncode == 0, f"{path} is not effectively ignored"


def test_record_preserves_urls_pins_and_caveats():
    record = RECORD.read_text()
    for path, (url, pin) in REMOVED.items():
        assert path in record, path
        assert url in record, url
        assert pin in record, pin
    for needle in (
        "50061406926",
        "persist-credentials: false",
        "no license",
        "proprietary",
        "reference use only",
        "never committed",
    ):
        assert needle.lower() in record.lower(), needle


def test_restore_script_keeps_pin_without_gitlink():
    script = (ROOT / "backend/scripts/restore_jambu_dedr.py").read_text()
    assert REMOVED["reports/jambu-dedr"][1] in script
    assert REMOVED["reports/jambu-dedr"][0] in script
    assert "the gitlink stays" not in script
    assert "gitignored" in script
