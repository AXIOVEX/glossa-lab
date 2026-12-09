#!/usr/bin/env python3
"""TC-127-03 (design form) and TC-127-04 (consequence and
non-interference form) for Spec 127. Payload verdict = exit code."""
import hashlib, os, subprocess, sys

SPEC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(SPEC_DIR))
fails = []

spec = open(os.path.join(SPEC_DIR, "spec.md")).read()
flat = " ".join(spec.split())

# TC-127-03: the design is stated with no gap an execution could
# fill by choice.
for needle in [
    "SHA-256(text) mod 2",
    "157 fit / 178 score",
    "temple precinct",
    "burial ground",
    "ostrac → ostracon",
    "the object is described as \"wooden\"",
    "Laplace smoothing α = 1",
    "random.Random(12701)",
    "random.Random(12702)",
    "B = 999",
    "Δ ≥ 0.05",
    "l- is not probe-decidable",
    "at least 2 score-subset texts",
    "fewer than 10 anchors are eligible",
    "Rule S (split discipline)",
    "Rule C (context only)",
    "Rule G (candidate grade and contact boundary)",
    "Rule P (preflight gate)",
    "TH-1 (preflight admissibility)",
    "TH-2 (preflight class floor)",
    "TH-3 (scoring eligibility)",
    "TH-4 (scoring bar)",
    "TH-5 (reading discipline)",
    "not carried",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"TC-127-03 spec.md missing: {needle}")
tc_md = open(os.path.join(SPEC_DIR, "test-cases.md")).read()
if "At registration, no vector has been built, no preflight has been run, and nothing has been scored." not in " ".join(tc_md.split()):
    fails.append("TC-127-03 test-cases.md missing the registration-state statement")

# No execution output exists at registration.
records = os.path.join(SPEC_DIR, "records")
for name in os.listdir(records):
    if name.startswith("execution"):
        fails.append(f"TC-127-03 unexpected execution artifact at registration: {name}")

# TC-127-04: the consequence map's forms are all on the face, and the
# registration package touches no other spec's tree.
for needle in [
    "no scoreable output",
    "closes at the preflight",
    "filed as a finding about the channel and the information available",
    "The bar is never moved to fit a result",
    "ranked candidate sets with margins — generator output",
    "standings move only through the program's existing frozen gates",
    "PROGRAM-STATE.md is not edited by this leg",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"TC-127-04 spec.md missing: {needle}")

diff = subprocess.run(
    ["git", "-C", REPO, "diff", "--name-only", "origin/main"],
    capture_output=True, text=True)
if diff.returncode != 0:
    fails.append(f"TC-127-04 git diff failed: {diff.stderr.strip()}")
else:
    for path in diff.stdout.split():
        if path.startswith("specs/") and not path.startswith(
                "specs/127-context-channel/"):
            fails.append(f"TC-127-04 foreign spec path in diff: {path}")
untracked = subprocess.run(
    ["git", "-C", REPO, "status", "--porcelain"],
    capture_output=True, text=True)
for line in untracked.stdout.splitlines():
    path = line[3:].strip()
    if path.startswith("specs/") and not path.startswith(
            "specs/127-context-channel/"):
        fails.append(f"TC-127-04 foreign spec path in status: {path}")

if fails:
    print("TC-127-03/04 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-127-03 PASS")
print("TC-127-04 PASS")
