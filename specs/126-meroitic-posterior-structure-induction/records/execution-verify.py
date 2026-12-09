#!/usr/bin/env python3
"""Spec 126 - independent recomputation (TC-126-05).

Recomputes every verdict figure of the P-0 control and the
conformance preflight from the filed outputs alone (the per-form
and per-text records inside control-output.json and
preflight-output.json), sharing no code with the harness beyond
the corpus pins and the registered floors. Prints one line per
figure with AGREE / DISAGREE and exits 0 iff every figure agrees.
"""

import json
import math
import sys
from fractions import Fraction

FLOOR_F1 = Fraction(4, 5)
FLOOR_P2 = Fraction(9, 10)
CAP_RATIO = Fraction(1, 5)
TEMPLATE_ORDER = ["invocation", "presentation", "filiation1",
                  "filiation2", "offering", "closing"]


def median_fraction(vals):
    vals = sorted(vals)
    m = len(vals)
    return vals[m // 2] if m % 2 else (vals[m // 2 - 1] + vals[m // 2]) / 2


def boundary_f1(pred, gold):
    p, g = set(pred), set(gold)
    tp = len(p & g)
    if not p and not g:
        return Fraction(1)
    if not p or not g:
        return Fraction(0)
    return Fraction(2 * tp, 2 * tp + (len(p - g)) + (len(g - p)))


def main(control_path, preflight_path):
    lines = []
    ok = True

    def agree(name, filed, recomputed):
        nonlocal ok
        good = str(filed) == str(recomputed)
        ok = ok and good
        lines.append("%s: filed %s, recomputed %s - %s"
                     % (name, filed, recomputed,
                        "AGREE" if good else "DISAGREE"))

    if control_path != "-":
        ctl = json.load(open(control_path))
        li = ctl["leg_i_segmentation"]
        f1s = {}
        for form, gold in li["per_form_gold_boundaries"].items():
            f1s[form] = boundary_f1(
                li["per_form_pred_boundaries"][form], gold)
        agree("P-0 leg (i) per-form F1",
              li["per_form_f1"],
              {k: str(v) for k, v in sorted(f1s.items())})
        med = median_fraction(list(f1s.values()))
        agree("P-0 leg (i) median F1", li["median_f1"], med)
        agree("P-0 leg (i) pass", li["pass"], med >= FLOOR_F1)
        lii = ctl["leg_ii_partials"]
        props = set(lii["proposal_set"])
        gold = set(lii["gold_endings"])
        prec = (Fraction(len(props & gold), len(props))
                if props else Fraction(0))
        agree("P-0 leg (ii) precision", lii["precision"], prec)
        ratio = (Fraction(lii["shuffle_proposal_count"], len(props))
                 if props else None)
        agree("P-0 leg (ii) shuffle ratio", lii["shuffle_ratio"],
              ratio)
        agree("P-0 leg (ii) pass", lii["pass"],
              prec >= FLOOR_F1 and ratio is not None
              and ratio <= CAP_RATIO)
        agree("P-0 pass", ctl["pass"],
              bool(li["pass"] and lii["pass"]))
        num = ctl["leg_iii_numeral_measurement"]
        share = (Fraction(num["numeral_types_in_modal_class"],
                          len(num["numeral_types_present"]))
                 if num["numeral_types_present"] else None)
        agree("P-0 leg (iii) modal share",
              num["share_in_modal_class"], share)

    if preflight_path != "-":
        pf = json.load(open(preflight_path))
        p1 = pf["P-1"]
        med = median_fraction([Fraction(v) for v in
                               p1["per_form_f1"].values()])
        agree("P-1 median F1", p1["median_f1"], med)
        agree("P-1 n forms", p1["n_forms"], len(p1["per_form_f1"]))
        agree("P-1 pass", p1["pass"], med >= FLOOR_F1)
        p2 = pf["P-2"]
        matches = 0
        for rec in p2["per_text"]:
            want = [s for s in TEMPLATE_ORDER
                    if s in rec["label_present"]]
            if rec["induced_sequence"] == want:
                matches += 1
        rate = Fraction(matches, len(p2["per_text"]))
        agree("P-2 matches", p2["sequence_matches"], matches)
        agree("P-2 match rate", p2["match_rate"], rate)
        ent = p2["slot_entropy"]
        name_max = bool(ent) and \
            max(ent, key=lambda s: ent[s]) == "presentation"
        agree("P-2 name-slot max", p2["name_slot_is_max_entropy"],
              name_max)
        agree("P-2 pass", p2["pass"],
              rate >= FLOOR_P2 and name_max)
        agree("P-2 yield", p2["yield"],
              sum(1 for v in p2["yield_by_slot"].values() if v))
        agree("P-2 shuffle yield", p2["shuffle_yield"],
              sum(1 for v in p2["shuffle_yield_by_slot"].values()
                  if v))
        p3 = pf["P-3"]
        props = set(p3["proposal_set"])
        gold = set(p3["gold_suffix_string_set"])
        prec = (Fraction(len(props & gold), len(props))
                if props else Fraction(0))
        agree("P-3 precision", p3["precision"], prec)
        agree("P-3 proposal hits", p3["proposal_hits"],
              len(props & gold))
        ratio = (Fraction(p3["shuffle_proposal_count"], len(props))
                 if props else None)
        agree("P-3 shuffle ratio", p3["shuffle_proposal_ratio"],
              ratio)
        slot_ratio = (Fraction(p3["slot_yield_shuffle"],
                               p3["slot_yield_real"])
                      if p3["slot_yield_real"] else None)
        agree("P-3 slot-yield ratio", p3["slot_yield_ratio"],
              slot_ratio)
        agree("P-3 pass", p3["pass"],
              prec >= FLOOR_F1 and ratio is not None
              and ratio <= CAP_RATIO and slot_ratio is not None
              and slot_ratio <= CAP_RATIO)
        agree("PASS IN FULL", pf["pass_in_full"],
              bool(p1["pass"] and p2["pass"] and p3["pass"]))

    for line in lines:
        print(line)
    print("VERDICT:", "ALL AGREE" if ok else "DISAGREEMENT")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
