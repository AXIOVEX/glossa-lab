#!/usr/bin/env python3
"""Spec 117 execution — mechanical comparison, 2026-12-04.

Compares the frozen ICS 196 entry of the Spec 096 corpus
(specs/096-eteocypriot-program/corpus/corpus.json, pinned at
SHA-256 2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597)
against the adjudicated edition transcription established by the
two independent passes over the custody witness (Masson, Les
inscriptions chypriotes syllabiques, no. 196, pp. 206-209; custody
copy SHA-256 629d6829234b6c3b2bc0ef28c30e63e0515147275f3e401866389cd24809d72f;
pass records: records/pass-a-2026-12-04.md and
records/pass-b-2026-12-04.md; adjudication: the two passes agreed at
every sign, every certainty status, and every printed word division;
the only adjudicated print feature is the queried divider "·?"
printed after ke-ra-ke-re-tu-lo-se in line 2, which is a mark on
the boundary, not a sign).

The edition transcription below is encoded exactly as the passes
read the printed text of p. 207: words as divided by the printed
"·" dividers; the "- :" construction is the edition's mark for a
word continuing across the stone's break (p. 207 n. 1), not a word
division, so u-mi-e-sa-i-mu-ku-la-i-la-sa-na (line 1) and
ta-ka-na-?-?-so-ti (line 2) are single segments. Certainty: a sign
is "plain" unless the edition prints it bracketed (restored) or as
"?" (unread); the edition prints no underdotted sign in this text.

Classification per spec.md §4: AGREE; SIGN (identity differs);
CERTAINTY (certainty differs, identity the same); SEGMENTATION
(boundary placement differs). Boundaries are compared as rows of
their own, numbered by the position they follow.

Run from the repository root. Payload exit 0 on completion; the
script asserts the frozen object's profile (54 signs, segment
lengths [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5]) before comparing.
"""

import hashlib
import json
import sys

CORPUS = "specs/096-eteocypriot-program/corpus/corpus.json"
CORPUS_SHA256 = "2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597"

# The adjudicated edition transcription (see docstring). Each sign is
# (value, certainty) with certainty in {plain, restored, unread}.
def seg(*signs):
    return [(s, "unread" if s == "?" else "plain") for s in signs]

EDITION_LINES = [
    [  # line 1
        seg("a", "na"),
        seg("ma", "to", "ri"),
        seg("u", "mi", "e", "sa", "i", "mu", "ku", "la", "i", "la", "sa", "na"),
        seg("a", "ri", "si", "to", "no", "se"),
        seg("a", "ra", "to", "wa", "na", "ka", "so", "ko", "o", "se"),
    ],
    [  # line 2
        seg("ke", "ra", "ke", "re", "tu", "lo", "se"),
        seg("ta", "ka", "na", "?", "?", "so", "ti"),
        seg("a", "lo"),
        seg("ka", "i", "li", "po", "ti"),
    ],
]


def parse_frozen_token(tok):
    if tok == "?":
        return ("?", "unread")
    if tok.startswith("[") and tok.endswith("]"):
        return (tok[1:-1], "restored")
    return (tok, "plain")


def flatten(lines):
    """Return (signs, boundaries): signs is a list of (value, certainty);
    boundaries is the set of positions (1-based) a segment boundary
    follows."""
    signs, boundaries = [], set()
    for line in lines:
        for segment in line:
            for token in segment:
                signs.append(token)
            boundaries.add(len(signs))
    return signs, boundaries


def main():
    raw = open(CORPUS, "rb").read()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == CORPUS_SHA256, f"frozen object pin mismatch: {digest}"
    corpus = json.loads(raw)
    entry = next(i for i in corpus["inscriptions"] if i["id"] == "ICS196")
    frozen_lines = [
        [[parse_frozen_token(t) for t in segment] for segment in line["segments"]]
        for line in entry["eteocypriot_lines"]
    ]
    frozen_signs, frozen_bounds = flatten(frozen_lines)
    edition_signs, edition_bounds = flatten(EDITION_LINES)

    lengths = [len(s) for line in frozen_lines for s in line]
    assert lengths == [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5], lengths
    assert len(frozen_signs) == 54 and len(edition_signs) == 54, (
        len(frozen_signs), len(edition_signs))

    print(f"frozen corpus pin verified: {digest}")
    print(f"positions compared: 54; frozen boundaries: "
          f"{sorted(frozen_bounds - {54})}; edition boundaries: "
          f"{sorted(edition_bounds - {54})}")
    print()
    print("POSITION TABLE (frozen vs edition of record)")
    counts = {"AGREE": 0, "SIGN": 0, "CERTAINTY": 0}
    for pos, ((fv, fc), (ev, ec)) in enumerate(
            zip(frozen_signs, edition_signs), start=1):
        if fv != ev:
            cls = "SIGN"
        elif fc != ec:
            cls = "CERTAINTY"
        else:
            cls = "AGREE"
        counts[cls] += 1
        if cls != "AGREE":
            print(f"  position {pos}: frozen {fv}/{fc} vs edition "
                  f"{ev}/{ec} -> {cls}")
    print(f"  (all other positions AGREE)")
    print(f"position classes: {counts}")
    print()
    print("BOUNDARY TABLE (boundary after position N)")
    bcounts = {"AGREE": 0, "SEGMENTATION": 0}
    for b in sorted((frozen_bounds | edition_bounds) - {54}):
        in_f, in_e = b in frozen_bounds, b in edition_bounds
        cls = "AGREE" if in_f == in_e else "SEGMENTATION"
        bcounts[cls] += 1
        print(f"  after {b}: frozen {'boundary' if in_f else 'none'} vs "
              f"edition {'boundary' if in_e else 'none'} -> {cls}")
    print(f"boundary classes: {bcounts}")
    print()
    print("NAMED POSITIONS (spec.md §3)")
    for pos in (23, 33, 40):
        fv, fc = frozen_signs[pos - 1]
        ev, ec = edition_signs[pos - 1]
        cls = "AGREE" if (fv, fc) == (ev, ec) else "DIFFERS"
        print(f"  position {pos} (-se): frozen {fv}/{fc} vs edition "
              f"{ev}/{ec} -> {cls}")
    fv, fc = frozen_signs[30]
    ev, ec = edition_signs[30]
    cls = "AGREE" if (fv, fc) == (ev, ec) else "DIFFERS"
    print(f"  position 31 (ko): frozen {fv}/{fc} vs edition {ev}/{ec} -> {cls}")
    for b in (10, 14):
        cls = "AGREE" if (b in frozen_bounds) == (b in edition_bounds) \
            else "SEGMENTATION"
        print(f"  boundary after {b} (the -i sign at {b}): frozen "
              f"{'final' if b in frozen_bounds else 'internal'} vs edition "
              f"{'final' if b in edition_bounds else 'internal'} -> {cls}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
