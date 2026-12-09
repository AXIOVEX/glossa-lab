#!/usr/bin/env python3
"""TC-127-05 — execution reproduction for Spec 127. Payload verdict =
exit code. Re-runs the filed execution script into a temporary
directory (with the custody environment of record) and byte-diffs
its results against the filed execution-results-2026-12-07.json."""
import os, subprocess, sys, tempfile

SPEC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RECORDS = os.path.join(SPEC_DIR, "records")
SCRIPT = os.path.join(RECORDS, "execution-2026-12-07.py")
FILED = os.path.join(RECORDS, "execution-results-2026-12-07.json")

fails = []
if not os.path.exists(SCRIPT):
    fails.append(f"execution script absent: {SCRIPT}")
if not os.path.exists(FILED):
    fails.append(f"filed results absent: {FILED}")

if not fails:
    with tempfile.TemporaryDirectory() as td:
        p = subprocess.run([sys.executable, SCRIPT, td],
                           capture_output=True, text=True)
        if p.returncode != 0:
            fails.append(f"execution re-run exited {p.returncode}: "
                         f"{p.stdout[-500:]} {p.stderr[-500:]}")
        else:
            rerun = os.path.join(td, "execution-results-2026-12-07.json")
            a = open(FILED, "rb").read()
            b = open(rerun, "rb").read()
            if a != b:
                fails.append("re-run results differ from the filed results "
                             f"({len(a)} bytes filed vs {len(b)} bytes re-run)")

if fails:
    print("TC-127-05 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-127-05 PASS")
