#!/usr/bin/env python3
"""TC-117-02 — frozen-object reproduction for Spec 117. Payload verdict = exit code.

Re-derives the ICS 196 entry from specs/096-eteocypriot-program/corpus/
corpus.json at its pin and asserts the registered profile: 11 segments,
lengths [2,3,5,4,3,6,10,7,7,2,5], 54 signs, -se at flattened positions
23/33/40, segment-final -i at 10 and 14, ko at 31, [sa] at 9, unread
signs at 44-45.
"""
import hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # repo root
CORPUS = os.path.join(ROOT, "specs/096-eteocypriot-program/corpus/corpus.json")
PIN = "2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597"

fails = []
raw_bytes = open(CORPUS, "rb").read()
digest = hashlib.sha256(raw_bytes).hexdigest()
if digest != PIN:
    fails.append(f"corpus.json SHA-256 {digest} != pin {PIN}")

raw = json.loads(raw_bytes)
entry = None
for ins in raw["inscriptions"]:
    if ins.get("id") == "ICS196":
        entry = ins
if entry is None:
    fails.append("no ICS196 inscription in the frozen corpus")
    print("TC-117-02 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)

segs = []
for ln in entry["eteocypriot_lines"]:
    for seg in ln["segments"]:
        if seg:
            segs.append(list(seg))
lengths = [len(s) for s in segs]
flat = [t for s in segs for t in s]
bounds = []
acc = 0
for L in lengths:
    acc += L
    bounds.append(acc)

if len(segs) != 11:
    fails.append(f"segments {len(segs)} != 11")
if lengths != [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5]:
    fails.append(f"length vector {lengths} != [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5]")
if len(flat) != 54:
    fails.append(f"signs {len(flat)} != 54")

def at(p):
    return flat[p - 1]

if [i + 1 for i, s in enumerate(flat) if s == "se"] != [23, 33, 40]:
    fails.append(f"-se positions {[i + 1 for i, s in enumerate(flat) if s == 'se']} != [23, 33, 40]")
if at(10) != "i" or 10 not in bounds:
    fails.append("position 10 is not a segment-final -i")
if at(14) != "i" or 14 not in bounds:
    fails.append("position 14 is not a segment-final -i")
if at(31) != "ko":
    fails.append(f"position 31 = {at(31)} != ko")
if at(9) != "[sa]":
    fails.append(f"position 9 = {at(9)} != [sa]")
if at(44) != "?" or at(45) != "?":
    fails.append(f"positions 44-45 = {at(44)},{at(45)} != ?,?")

if fails:
    print("TC-117-02 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"TC-117-02 PASS — corpus.json SHA-256 {digest[:12]}… reproduces the "
      f"frozen ICS 196 entry exactly: 11 segments {lengths}, 54 signs, "
      "-se at 23/33/40, segment-final -i at 10 and 14, ko at 31, "
      "[sa] at 9, unread signs at 44-45.")
sys.exit(0)
