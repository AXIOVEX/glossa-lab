#!/usr/bin/env python3
"""TC-123-02 — object pin reproduction for Spec 123. Payload verdict = exit code.

Reads the objects of record from the custody paths named by
GLOSSA_LEXICON_PATH, GLOSSA_POOLS_DIR and GLOSSA_JOIN_DIR and checks
them against the section 2 pins.
"""
import hashlib, json, os, sys

fails = []

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

# Gold lexicon of record + the freeze rule (certain + apparatus cites
# Rilly 2016 or Rilly & de Voogt 2012) reproducing exactly 40 anchors.
LEX = os.environ.get("GLOSSA_LEXICON_PATH", "")
if not LEX or not os.path.exists(LEX):
    fails.append(f"gold lexicon absent: {LEX}")
else:
    got = sha256_file(LEX)
    if got != "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055":
        fails.append(f"gold lexicon sha256 {got} != pin")
    entries = json.load(open(LEX))
    if isinstance(entries, dict):
        entries = entries.get("entries", [])
    def cites_rilly(e):
        for s in e.get("sources", []):
            a = s.get("author", "")
            y = s.get("year")
            if "Rilly" in a and y == 2016:
                return True
            if "Rilly" in a and "Voogt" in a and y == 2012:
                return True
        return False
    n = sum(1 for e in entries
            if e.get("confidence") == "certain" and cites_rilly(e))
    if n != 40:
        fails.append(f"freeze rule over pinned lexicon returns {n} anchors != 40")

# Pools of record at their pins; 141 entries; 55 quarantine-flagged.
POOLS = os.environ.get("GLOSSA_POOLS_DIR", "")
pool_pins = {
    "contact-pool.json": "958c8c5d6cad64e9a76ed8c064eda7cb08149d973dd50e86148940a341cd13a6",
    "comparative-pool.json": "bb88c9ec0f028d9d0933207079784ed3bdd67ce5da39e180a6f900a8ac0be0fe",
    "coverage.json": "06411aa0dfe3700af66a2a1eb25fbb465902b0399e42e7c70fb83b0584084581",
    "SOURCES.md": "64bc753aac1bafdabf5abf23fda801669817652570f50ba58e07b3007f39e72a",
}
if not POOLS or not os.path.isdir(POOLS):
    fails.append(f"pools dir absent: {POOLS}")
else:
    total, quar = 0, 0
    for name, pin in pool_pins.items():
        p = os.path.join(POOLS, name)
        if not os.path.exists(p):
            fails.append(f"pool file absent: {p}")
            continue
        got = sha256_file(p)
        if got != pin:
            fails.append(f"{name}: sha256 {got} != pin {pin}")
    for name in ("contact-pool.json", "comparative-pool.json"):
        p = os.path.join(POOLS, name)
        if os.path.exists(p):
            d = json.load(open(p))
            rows = d if isinstance(d, list) else d.get("entries", [])
            total += len(rows)
            quar += sum(1 for r in rows if r.get("quarantine") is True)
    if total != 141:
        fails.append(f"pool entries {total} != 141")
    if quar != 55:
        fails.append(f"quarantine-flagged entries {quar} != 55")

# Joined corpus of record: texts-full.csv at the join record's pin.
JOIN = os.environ.get("GLOSSA_JOIN_DIR", "")
if not JOIN or not os.path.isdir(JOIN):
    fails.append(f"join dir absent: {JOIN}")
else:
    p = os.path.join(JOIN, "texts-full.csv")
    if not os.path.exists(p):
        fails.append(f"texts-full.csv absent: {p}")
    else:
        got = sha256_file(p)
        if not got.startswith("b731c7dd4c50725a"):
            fails.append(f"texts-full.csv sha256 {got} does not match the join record pin")
        summ = os.path.join(JOIN, "join-summary.json")
        if not os.path.exists(summ):
            fails.append("join-summary.json absent from the join dir")
        else:
            sj = json.load(open(summ))
            if sj.get("distinct_rem_keys") != 651:
                fails.append(f"join distinct_rem_keys {sj.get('distinct_rem_keys')} != 651")
            kbp = sj.get("keys_by_partition", {})
            if kbp.get("CANDIDATE_NEW_SEALED") != 434:
                fails.append(f"join CANDIDATE_NEW_SEALED {kbp.get('CANDIDATE_NEW_SEALED')} != 434")
            if sj.get("page_units_total") != 18612:
                fails.append(f"join page_units_total {sj.get('page_units_total')} != 18612")

if fails:
    print("TC-123-02 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-123-02 PASS")
