#!/usr/bin/env python3
"""TC-128-03 (generator, preflight, and ranking form) and TC-128-04
(consequence and non-interference form) for Spec 128.
Payload verdict = exit code."""
import hashlib, os, subprocess, sys

SPEC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(SPEC_DIR))
fails = []

spec = open(os.path.join(SPEC_DIR, "spec.md")).read()
flat = " ".join(spec.split())

# TC-128-03: the design is stated with no gap an execution could
# fill by choice.
for needle in [
    "α = 0.1",
    "F = L_sign − (L_data + L_dict) − 2·M",
    "20,000 proposals per restart, 8 restarts",
    "T from 2.0 to 0.05",
    "seed + 700000",
    "30-sign subset",
    "realizability guard",
    "globally permuting the 54 tokens of true replicates 0–9",
    "Base seed 128001",
    "128101 + r",
    "128201 + r",
    "128901 + j",
    "median morpheme-boundary F1",
    "≥ 0.80",
    "strictly exceeds the maximum penalized fit over the 20 false-positive replicates",
    "80 slots; duplicates by cut set collapsed",
    "reported, never scored",
    "The design revisions against Spec 116, stated",
    "No control is generated, no search is run, and no candidate is produced by this registration",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"TC-128-03 spec.md missing: {needle}")
tc_md = open(os.path.join(SPEC_DIR, "test-cases.md")).read()
if "At registration, no control has been generated, no search has been run, and no candidate exists." not in " ".join(tc_md.split()):
    fails.append("TC-128-03 test-cases.md missing the registration-state statement")

# No execution output exists at registration.
records = os.path.join(SPEC_DIR, "records")
for name in os.listdir(records):
    if name.startswith("execution") or name.startswith("harness"):
        fails.append(f"TC-128-03 unexpected execution artifact at registration: {name}")

# TC-128-04: the consequence map's forms are all on the face, and the
# registration package touches no other spec's tree.
for needle in [
    "Outcome A — at least one candidate at or above the admission line",
    "ADMITTED CANDIDATES",
    "Outcome B — no candidate at or above the line",
    "NO ADMITTED CANDIDATE AT THIS FREEZE",
    "future work through the frozen gates of Specs 091, 096, and 101 under a new freeze",
    "the study closes with per-replicate recovery and separation figures",
]:
    if " ".join(needle.split()) not in flat:
        fails.append(f"TC-128-04 spec.md missing: {needle}")

corpus = os.path.join(REPO, "specs/096-eteocypriot-program/corpus/corpus.json")
h = hashlib.sha256(open(corpus, "rb").read()).hexdigest()
if h != "130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8":
    fails.append(f"TC-128-04 corpus pin moved: {h}")

diff = subprocess.run(
    ["git", "-C", REPO, "diff", "--name-only", "origin/main"],
    capture_output=True, text=True)
if diff.returncode != 0:
    fails.append(f"TC-128-04 git diff failed: {diff.stderr.strip()}")
else:
    for path in diff.stdout.split():
        if path.startswith("specs/") and not path.startswith(
                "specs/128-eteocypriot-candidate-ranking/"):
            fails.append(f"TC-128-04 foreign spec path in diff: {path}")
untracked = subprocess.run(
    ["git", "-C", REPO, "status", "--porcelain"],
    capture_output=True, text=True)
for line in untracked.stdout.splitlines():
    path = line[3:].strip()
    if path.startswith("specs/") and not path.startswith(
            "specs/128-eteocypriot-candidate-ranking/"):
        fails.append(f"TC-128-04 foreign spec path in status: {path}")

if fails:
    print("TC-128-03/04 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-128-03 PASS")
print("TC-128-04 PASS")
