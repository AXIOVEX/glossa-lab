#!/usr/bin/env python3
"""TC-122-02 — package pin reproduction for Spec 122. Payload verdict = exit code.

Reads the package files from the directory named by GLOSSA_PKG122_DIR
(the staged package copy verified against the section 2 pins).
"""
import hashlib, json, os, sys
from collections import Counter

PKG = os.environ.get("GLOSSA_PKG122_DIR", "")
fails = []

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

expect = {
    "witnesses-dev.jsonl": ("2cfe5caa97ede56d9c67573e4d92f4c4d4a56d58e514f9c27aecc692f206b9bb",
                            "9a4988e15f10b530600897a0af1144aedf273555de5c104aec59e36e675f2c31", 78),
    "witnesses-generation.jsonl": ("028a6fca55b9f8b1c2fdfe58b02dee3164561670250850c11d5571601a3315a9",
                                   "c31fde53426fdc96945cdc2f4f6ca5c2dfc28a7a20b9868916278c6d850fe560", 146),
}
rows = []
for name, (fhash, spin, n) in expect.items():
    p = os.path.join(PKG, name)
    if not os.path.exists(p):
        fails.append(f"package file absent: {p}")
        continue
    got = sha256_file(p)
    if got != fhash:
        fails.append(f"{name}: file sha256 {got} != pin {fhash}")
    rs = [json.loads(l) for l in open(p) if l.strip()]
    if len(rs) != n:
        fails.append(f"{name}: {len(rs)} rows != {n}")
    ids = sorted(r["record_id"] for r in rs)
    pin = hashlib.sha256("\n".join(ids).encode()).hexdigest()
    if pin != spin:
        fails.append(f"{name}: split pin {pin} != pin of record {spin}")
    rows += rs

if rows:
    if len(rows) != 224:
        fails.append(f"total rows {len(rows)} != 224")
    if len({r['record_id'] for r in rows}) != 224:
        fails.append("record_ids not distinct")
    rc = Counter(r["record_class"] for r in rows)
    if rc != {"witness": 137, "context": 87}:
        fails.append(f"record_class census {dict(rc)}")
    vn = Counter(r["venue"] for r in rows)
    if vn != {"met": 78, "commons": 112, "cleveland": 34}:
        fails.append(f"venue census {dict(vn)}")
    if any(r["language"] != "eteocypriot" for r in rows):
        fails.append("a row does not carry the blanket language field")
    if any(r["sign_id_sequence"] is not None for r in rows):
        fails.append("a row carries a sign_id_sequence")
    ts = Counter((r["record_class"], r["transcription_status"]) for r in rows)
    if ts.get(("witness", "not started")) != 137 or ts.get(("context", "n/a — context material")) != 87:
        fails.append(f"transcription_status census {dict(ts)}")

if fails:
    print("TC-122-02 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-122-02 PASS")
