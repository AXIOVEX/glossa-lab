#!/usr/bin/env python3
"""Spec 132 change gate: non-exempt changes carry a spec bundle.

Standard library only, no network, no secrets, so it is safe on
fork pull requests. Diffs from the merge base of --base and --head
to --head (renames detected; both sides of a rename or copy count,
deletions count) and reads bundle files from the head tree.

Exempt, exhaustively: README.md; Markdown under docs/ except
docs/governance/**, docs/REQUIREMENTS.md and docs/TESTS.md; a change
whose every path is a modification of one of the three named
package-lock.json files; an empty diff. Everything else requires at
least one touched governing specs/NNN-name/ bundle (non-empty
spec.md and test-cases.md; aee-claims.json with unique claim ids and,
per claim, non-empty text, non-empty falsification_tests, and a
relative source_ref existing at head). Every bundle whose core files
are touched must validate. The gate proves a bundle is present and
well formed, never that it is true or adequate; review does that.

Invited outside contributions: the maintainer adds the spec bundle
to the contributor branch before merge. Authorship is not checked.
"""

from __future__ import annotations

import argparse
import json
import posixpath
import re
import subprocess
import sys
from pathlib import Path

CORE = ("spec.md", "aee-claims.json", "test-cases.md")
LOCKFILES = {
    "package-lock.json",
    "frontend/package-lock.json",
    "cloud/edge/package-lock.json",
}
DOCS_NOT_EXEMPT = {"docs/REQUIREMENTS.md", "docs/TESTS.md"}
SPEC_RE = re.compile(r"^specs/(\d{3}-[^/]+)/(.+)$")
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"


def git(root: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, check=check
    )


def changed(root: Path, base: str, head: str) -> list[tuple[str, str]]:
    """(status letter, path) pairs; renames/copies yield both paths."""
    if base == EMPTY_TREE:
        start = base
    else:
        mb = git(root, "merge-base", base, head, check=False)
        if mb.returncode != 0:
            raise SystemExit(f"change gate: no merge base for {base}..{head}")
        start = mb.stdout.decode().strip()
    out = git(
        root, "diff", "--name-status", "-z", "--find-renames", start, head
    ).stdout.decode()
    parts = [p for p in out.split("\0") if p]
    pairs: list[tuple[str, str]] = []
    i = 0
    while i < len(parts):
        status = parts[i]
        i += 1
        letter = status[0]
        if letter in "RC":
            pairs.append((letter, parts[i]))
            pairs.append((letter, parts[i + 1]))
            i += 2
        else:
            pairs.append((letter, parts[i]))
            i += 1
    return pairs


def exempt(path: str) -> bool:
    if path == "README.md":
        return True
    return (
        path.startswith("docs/")
        and path.endswith(".md")
        and not path.startswith("docs/governance/")
        and path not in DOCS_NOT_EXEMPT
    )


def show(root: Path, head: str, path: str) -> bytes | None:
    p = git(root, "show", f"{head}:{path}", check=False)
    return p.stdout if p.returncode == 0 else None


def validate_bundle(root: Path, head: str, name: str) -> list[str]:
    errors: list[str] = []
    base = f"specs/{name}"
    for core in ("spec.md", "test-cases.md"):
        data = show(root, head, f"{base}/{core}")
        if not data or not data.strip():
            errors.append(f"{base}/{core}: missing or empty at head")
    data = show(root, head, f"{base}/aee-claims.json")
    if not data:
        return errors + [f"{base}/aee-claims.json: missing at head"]
    try:
        claims = json.loads(data)["claims"]
    except (ValueError, KeyError, TypeError) as exc:
        return errors + [f"{base}/aee-claims.json: unreadable ({exc})"]
    if not isinstance(claims, list) or not claims:
        return errors + [f"{base}/aee-claims.json: claims must be a non-empty list"]
    seen: set[str] = set()
    for claim in claims:
        if not isinstance(claim, dict):
            errors.append(f"{base}: claim is not an object")
            continue
        cid = claim.get("id")
        if not isinstance(cid, str) or not cid.strip():
            errors.append(f"{base}: claim without a non-empty id")
            continue
        if cid in seen:
            errors.append(f"{base}: duplicate claim id {cid}")
        seen.add(cid)
        if not isinstance(claim.get("text"), str) or not claim["text"].strip():
            errors.append(f"{base} {cid}: empty text")
        tests = claim.get("falsification_tests")
        if (
            not isinstance(tests, list)
            or not tests
            or not all(isinstance(t, str) and t.strip() for t in tests)
        ):
            errors.append(f"{base} {cid}: falsification_tests missing or empty")
        ref = claim.get("source_ref")
        if not isinstance(ref, str) or not ref.strip() or ref.startswith("/"):
            errors.append(f"{base} {cid}: source_ref missing or absolute")
            continue
        candidates = [posixpath.normpath(f"{base}/{ref}"), posixpath.normpath(ref)]
        if any(c.startswith("../") or c == ".." for c in candidates[:1]) or not any(
            not c.startswith("../") and show(root, head, c) is not None
            for c in candidates
        ):
            errors.append(f"{base} {cid}: source_ref {ref!r} does not exist at head")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    parser.add_argument(
        "--root", type=Path, default=Path(__file__).resolve().parents[2]
    )
    args = parser.parse_args()
    pairs = changed(args.root, args.base, args.head)
    if not pairs:
        print("change gate: PASS (empty diff)")
        return 0
    if all(s == "M" and p in LOCKFILES for s, p in pairs):
        print(f"change gate: PASS (lockfile-only: {sorted(p for _, p in pairs)})")
        return 0
    non_exempt = sorted({p for _, p in pairs if not exempt(p)})
    if not non_exempt:
        print(f"change gate: PASS (exempt only: {sorted({p for _, p in pairs})})")
        return 0
    touched: dict[str, bool] = {}
    for path in non_exempt:
        m = SPEC_RE.match(path)
        if m:
            touched[m.group(1)] = touched.get(m.group(1), False) or m.group(2) in CORE
    errors: list[str] = []
    governing = []
    for name, core_touched in sorted(touched.items()):
        bundle_errors = validate_bundle(args.root, args.head, name)
        if not bundle_errors:
            governing.append(name)
        elif core_touched:
            errors.extend(bundle_errors)
    if not governing:
        errors.append(
            "no valid governing spec bundle touched; non-exempt paths: "
            + ", ".join(non_exempt)
            + ". Add or touch specs/NNN-name/ with spec.md, test-cases.md and "
            "aee-claims.json (maintainers register the bundle for invited "
            "outside contributions)."
        )
    if errors:
        print("change gate: FAIL")
        for error in errors:
            print(f"  - {error}")
        return 1
    print(f"change gate: PASS (governing: {', '.join(governing)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
