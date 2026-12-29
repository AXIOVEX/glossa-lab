#!/usr/bin/env python3
"""A-5 re-execution: the section 5.4.6 reflex set for proto-SON *m(a)-
under the program's correspondence criteria (section 4.2.5.3 / 4.2.8.2).

Registered study: specs/102-meroitic-fresh-affiliation-test/records/
a5-m-negation-correspondence-study-2026-12-29.md, sections 1-5 (the
population, the checks, and the outcome rule are fixed there, before
this run). This script assembles the cited reflex set from the Phase A
extraction files in custody, verifies every textual fact the fixed
rule applies against those files, tabulates the five scored reflexes,
and emits the tally and the outcome string under the study's section 5
rule. It modifies nothing.

Inputs (custody, hash-verified against the extraction tree's filed
SHA256SUMS.txt before any scoring):
  correspondence_series.jsonl  (4.2.8.2 proto-SON set, pp. 309-310;
                                4.2.5.2 proto-Nubian set, pp. 231-232)
  morphology54_records.jsonl   (section 5.4.6 record)
  annexe_series.jsonl          (attestation layer: series 112/178/199)
Output: a5_result.json in the extraction tree's checks-a5a6/ folder,
and the same table on stdout.
"""
import hashlib
import json
import sys
from pathlib import Path

EXTRACT = Path(
    "/home/tpierson/.chronomesh/worktrees/glossa/glossa-custody/"
    "spec102/rilly-2010-extraction-2026-12-28"
)
DATA = EXTRACT / "data"
OUT = EXTRACT / "checks-a5a6"

FILES = ["correspondence_series.jsonl", "morphology54_records.jsonl",
         "annexe_series.jsonl"]


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    h.update(p.read_bytes())
    return h.hexdigest()


def verify_pins() -> dict:
    sums = {}
    for line in (EXTRACT / "SHA256SUMS.txt").read_text().splitlines():
        parts = line.split()
        if len(parts) == 2:
            key = parts[1].lstrip("*")
            if key.startswith("./"):
                key = key[2:]
            sums[key] = parts[0]
    pins = {}
    for name in FILES:
        rel = f"data/{name}"
        actual = sha256(DATA / name)
        filed = sums.get(rel) or sums.get(name)
        pins[name] = {"sha256": actual, "matches_filed_sum": actual == filed}
        if filed is not None and actual != filed:
            raise SystemExit(f"PIN FAILURE: {name} does not match SHA256SUMS.txt")
    return pins


def load_jsonl(name):
    return [json.loads(l) for l in (DATA / name).read_text().splitlines() if l.strip()]


def main() -> int:
    pins = verify_pins()
    corr = load_jsonl("correspondence_series.jsonl")
    morph = load_jsonl("morphology54_records.jsonl")
    annexe = load_jsonl("annexe_series.jsonl")

    son = next(r for r in corr if r["dataset"] == "proto_son_correspondences"
               and r["page_start"] == 309)
    nub = next(r for r in corr if r["dataset"] == "proto_nubian_correspondences"
               and r["page_start"] == 231)
    neg = next(r for r in morph if r.get("subsection") == "5.4.6")
    son_t, nub_t, neg_t = son["text"], nub["text"], neg["text"]

    facts = {}
    def fact(key, haystack, needle):
        facts[key] = needle in haystack
        if not facts[key]:
            raise SystemExit(f"FACT FAILURE: {key}: {needle!r} not found")

    # The 4.2.8.2 set as extracted: header outcome row and exemple 2 cells.
    fact("son_header_row", son_t, "*m m *m m *m m")
    fact("son_ex2_nara", son_t, "mà-")
    fact("son_ex2_nubian", son_t, "*m(a)-")
    fact("son_ex2_taman", son_t, "mV")
    fact("son_ex2_nyima", son_t, "fá")
    fact("son_ex2_gloss", son_t, "négation")
    # The only *m > /f/ development the apparatus states, with its
    # conditioning (internal position), and the particle's environment
    # (an independent particle placed before the verb: word-initial).
    fact("nyima_conditioning_stated", son_t, "généralement attesté en position interne")
    fact("nyima_particle_initial", son_t, "particule indépendante")
    fact("nyima_particle_preverbal", son_t, "se place")
    fact("nyima_dev_stated", son_t, "Le passage de")
    # Nubian attestation layer and its stated conditioning (4.2.5.2).
    fact("nub_example_actif", son_t, "ma-bara-t")
    fact("nub_regularity_stated", nub_t, "belle régularité")
    fact("nub_nk_conditioning", nub_t, "bloque le processus")
    fact("nub_midob_chain", nub_t, "*m > *b > /p/")
    # Section 5.4.6: the Meroitic comparand's own statement.
    fact("mer_exact_correspondence", neg_t, "correspond exactement")
    fact("mer_proto_form", neg_t, "proto-SON *m(a)")
    fact("mer_attestation", neg_t, "kdi-m-dh")
    # Attestation layer (not scored): the annexe series p. 309 names.
    att = {r["number"]: ("m-" in r["raw_text"] or "*m" in r["raw_text"]
                         or "négat" in r["raw_text"] or "mal" in r["raw_text"])
           for r in annexe if r["number"] in (112, 178, 199)}
    facts["annexe_attestation_series_present"] = sorted(att) == [112, 178, 199]

    # The fixed rule of study sections 4-5, applied to the verified facts.
    # Header outcome for proto-SON *m is m in every branch (fact
    # son_header_row). C-a admits a conditioned development only where
    # the apparatus states it AND the reflex's environment satisfies
    # the stated conditioning.
    reflexes = [
        {"id": "R1", "branch": "Meroitic", "form": "m-",
         "citation": "5.4.6, pp. 398-399",
         "c_a": "pass", "c_b": "pass", "c_c": "pass",
         "basis": "5.4.6 states the particle corresponds exactly, in form "
                  "and prefixed position, to proto-SON *m(a); initial m is "
                  "the set's stated outcome; the parenthesised *(a) "
                  "covers the unwritten vowel."},
        {"id": "R2", "branch": "Nara", "form": "mà-",
         "citation": "4.2.8.2 table, exemple 2, p. 309",
         "c_a": "pass", "c_b": "pass", "c_c": "pass",
         "basis": "Initial m is the branch's stated outcome for *m; the "
                  "cited vowel is a, the proto-form's own."},
        {"id": "R3", "branch": "Nubian", "form": "*m(a)-",
         "citation": "4.2.8.2 table, exemple 2, p. 309; attestation layer "
                     "4.2.5.2 table, exemple 2, pp. 231-232",
         "c_a": "pass", "c_b": "pass", "c_c": "pass",
         "basis": "Proto-Nubian *m is the stated outcome; the daughter "
                  "forms of 4.2.5.2 exemple 2 conform to that section's "
                  "stated sets including their stated conditioning (NK "
                  "*b blocked by a second nasal; Midob /p/ by the stated "
                  "chain *m > *b > /p/); the book states the reflexes "
                  "present 'une belle regularite'. Active attestation: "
                  "ma-bara-t."},
        {"id": "R4", "branch": "Taman", "form": "mV-",
         "citation": "4.2.8.2 table, exemple 2, p. 309",
         "c_a": "pass", "c_b": "pass", "c_c": "pass",
         "basis": "Initial m is the branch's stated outcome; the vowel "
                  "is cited as variable V, which the *(a) parenthesis "
                  "covers. Mararit, cited in the attached prose as "
                  "carrying the prefix actively with the same value, is "
                  "recorded under this branch citation, not scored "
                  "separately (study section 4)."},
        {"id": "R5", "branch": "Nyima", "form": "fá",
         "citation": "4.2.8.2 table, exemple 2, p. 309",
         "c_a": "fail", "c_b": "pass", "c_c": "pass",
         "basis": "Initial f is not the branch's stated outcome for *m "
                  "(header row: m, as in exemple 1). The only *m > /f/ "
                  "development the apparatus states is conditioned on "
                  "internal position ('generalement atteste en position "
                  "interne'); this reflex is an independent particle "
                  "placed before the verb, i.e. word-initial, so the "
                  "stated conditioning does not cover its environment. "
                  "C-a fails under the rule fixed in study section 4. "
                  "The book's mitigation stands on the record: the "
                  "development is real in Nyimang and the book itself "
                  "files fa as the reflex."},
    ]
    for r in reflexes:
        r["verdict"] = ("PASS" if all(r[k] == "pass" for k in ("c_a", "c_b", "c_c"))
                        else "FAIL")
    fails = sum(1 for r in reflexes if r["verdict"] == "FAIL")
    majority = len(reflexes) // 2 + 1
    if fails >= majority:
        outcome = ("FALSIFIER CONDITION MET: the reflex set fails for a "
                   "majority of the cited reflexes; candidate A-5 is "
                   "falsified on this basis.")
    else:
        outcome = ("FALSIFIER CONDITION NOT MET: the reflex set passes "
                   "for a majority of the cited reflexes; the confidence "
                   "review C102-7 asks for is merited on the claim's "
                   "stated ground.")

    result = {"study": "A-5 (C102-7) reflex-set re-execution, 2026-12-29",
              "pins": pins, "facts_verified": facts,
              "reflexes": reflexes,
              "scored": len(reflexes), "fails": fails,
              "majority_threshold": majority, "outcome": outcome}
    OUT.mkdir(exist_ok=True)
    (OUT / "a5_result.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=1))
    for r in reflexes:
        print(f"{r['id']} {r['branch']:9s} {r['form']:8s} "
              f"C-a {r['c_a']:4s} C-b {r['c_b']:4s} C-c {r['c_c']:4s} "
              f"-> {r['verdict']}")
    print(f"scored {len(reflexes)}, fails {fails}, majority {majority}")
    print(outcome)
    return 0


if __name__ == "__main__":
    sys.exit(main())
