#!/usr/bin/env python3
"""TC-116-02 — corpus reproduction for Spec 116. Payload verdict = exit code.

Applies Spec 110's derivation (obfuscation-harness load_eteocypriot)
to specs/096-eteocypriot-program/corpus/corpus.json and asserts the
registered profile: 11 sequences, lengths [2,3,5,4,3,6,10,7,7,2,5],
54 tokens, 32 sign types.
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
seqs = []
for ins in raw["inscriptions"]:
    if ins.get("stratum") != "primary-amathus":
        continue
    lines = ins.get("eteocypriot_lines") or []
    for ln in lines:
        for seg in ln["segments"]:
            if seg:
                seqs.append(list(seg))
    side = ins.get("eteocypriot_side") or []
    for ln in side:
        segs = ln.get("segments") if isinstance(ln, dict) else None
        if segs:
            for seg in segs:
                if seg:
                    seqs.append(list(seg))

lengths = [len(s) for s in seqs]
tokens = sum(lengths)
types = len({t for s in seqs for t in s})
if len(seqs) != 11:
    fails.append(f"sequences {len(seqs)} != 11")
if lengths != [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5]:
    fails.append(f"length vector {lengths} != [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5]")
if tokens != 54:
    fails.append(f"tokens {tokens} != 54")
if types != 32:
    fails.append(f"types {types} != 32")

if fails:
    print("TC-116-02 FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print(f"TC-116-02 PASS — corpus.json SHA-256 {digest[:12]}… reproduces exactly "
      f"11 sequences, lengths {lengths}, 54 tokens, 32 sign types under "
      "Spec 110's derivation.")
sys.exit(0)
