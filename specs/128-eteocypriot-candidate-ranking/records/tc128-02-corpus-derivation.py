#!/usr/bin/env python3
"""TC-128-02 — corpus derivation reproduction for Spec 128.
Payload verdict = exit code.

Asserts the corpus pin, executes the derivation of spec.md section 3
under an access guard (any read of a record's attested_forms_only
field is recorded and fails the check), and asserts the derived
stream, the anchored segments, and the unread signs.
"""
import hashlib, json, os, sys

SPEC_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(SPEC_DIR))
CORPUS = os.path.join(REPO, "specs/096-eteocypriot-program/corpus/corpus.json")
PIN = "130f5d3a7a3a0ca1b4f6e52be4730f1aee27f5b830b83e1461583e334a44aff8"
fails = []

raw = open(CORPUS, "rb").read()
got = hashlib.sha256(raw).hexdigest()
if got != PIN:
    fails.append(f"corpus sha256 {got} != pin {PIN}")

ACCESSED = []

class GuardedDict(dict):
    def __getitem__(self, key):
        if key == "attested_forms_only":
            ACCESSED.append(key)
        return super().__getitem__(key)
    def get(self, key, default=None):
        if key == "attested_forms_only":
            ACCESSED.append(key)
        return super().get(key, default)

data = json.loads(raw, object_pairs_hook=lambda pairs: GuardedDict(pairs))

if data.get("corpus_id") != "eteocypriot-pilot-corpus":
    fails.append(f"corpus_id {data.get('corpus_id')}")
if data.get("version") != "1.2.0":
    fails.append(f"corpus version {data.get('version')} != 1.2.0")
inscriptions = data["inscriptions"]
if len(inscriptions) != 6:
    fails.append(f"record count {len(inscriptions)} != 6")
ids = [ins["id"] for ins in inscriptions]
if ids != ["ICS196", "ANDROKLES-A", "ANDROKLES-B", "ICS217", "ICS194-195", "ICS193"]:
    fails.append(f"record ids {ids}")

# The derivation of spec.md section 3, executed exactly as registered.
seqs = []
for ins in inscriptions:
    if ins.get("stratum") != "primary-amathus":
        continue
    for ln in ins.get("eteocypriot_lines") or []:
        for seg in ln["segments"]:
            if seg:
                seqs.append(list(seg))
    side = ins.get("eteocypriot_side")
    if isinstance(side, list):
        for ln in side:
            segs = ln.get("segments") if isinstance(ln, dict) else None
            if segs:
                for seg in segs:
                    if seg:
                        seqs.append(list(seg))

want_lengths = [2, 3, 12, 6, 10, 7, 7, 2, 5]
lengths = [len(s) for s in seqs]
if lengths != want_lengths:
    fails.append(f"derived length vector {lengths} != {want_lengths}")
total = sum(lengths)
if total != 54:
    fails.append(f"derived sign count {total} != 54")

want_seg4 = ["a", "ri", "si", "to", "no", "se"]
want_seg5 = ["a", "ra", "to", "wa", "na", "ka", "so", "ko", "o", "se"]
if len(seqs) >= 5:
    if seqs[3] != want_seg4:
        fails.append(f"segment 4 {seqs[3]} != anchored a-ri-si-to-no-se")
    if seqs[4] != want_seg5:
        fails.append(f"segment 5 {seqs[4]} != anchored a-ra-to-wa-na-ka-so-ko-o-se")
if len(seqs) >= 7:
    if seqs[6].count("?") != 2:
        fails.append(f"segment 7 unread signs {seqs[6].count('?')} != 2")

if ACCESSED:
    fails.append(f"sealed-field access during derivation: {ACCESSED}")

raw2 = open(CORPUS, "rb").read()
if hashlib.sha256(raw2).hexdigest() != PIN:
    fails.append("corpus file changed during the check")

if fails:
    print("TC-128-02 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("TC-128-02 PASS")
