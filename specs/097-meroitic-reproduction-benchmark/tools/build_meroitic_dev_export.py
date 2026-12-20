#!/usr/bin/env python3
"""Build the Spec 097 development-only Meroitic frame-occurrence export.

Inputs (both pinned; the build refuses to run on any other bytes):
  --corpus       data/inscriptions.jsonl of the acquired inscription
                 corpus (Kovetsky build, git pin
                 145af0836c071e7c9796d37d4b36add00d347c8a, CC BY 4.0),
                 SHA-256 1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4
                 (the same pin Spec 129 files as CORPUS_PIN).
  --occurrences  pattern_occurrences.csv, the pattern-occurrence census
                 produced by the 2026-11-29 Co-scientist task 38 run over
                 that corpus, SHA-256
                 feb717870161b48423e65f290a32474334c57613c14cd5eaeb609a247e41a403.

Partition (Spec 097 campaign freeze v2 section 1, carried unchanged by
freeze v3): the basis is the corpus's distinct texts (the `text` field,
deduplicated exactly; 368 texts). A distinct text is held out iff
SHA-256(text) mod 10 == 0; the rest are development (335 / 33). The
build re-derives the split and refuses to proceed unless the filed
freeze census and strata table reproduce exactly.

An occurrence row is exported iff all of the following hold:
  * its genre is not funerary (the export's population is the
    nonfunerary frame-occurrence census the Co-scientist workspace
    workbooks carry);
  * its text (the row's open_text, which the build verifies equals the
    corpus row's text for its open_reading_key whenever that field is
    set) is one of the 368 basis texts;
  * that text is development under the freeze rule.

Rows failing the basis test are outside-basis exclusions: the freeze
assigns them no partition, so they are excluded and counted, never
guessed. Held-out rows are excluded and counted. No held-out, sealed,
reserve, or outside-basis text is written to the export.

Outputs: the export CSV and a counts JSON. Payload verdict = exit code.
Standard library only.
"""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter

CORPUS_SHA256 = "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4"
OCC_SHA256 = "feb717870161b48423e65f290a32474334c57613c14cd5eaeb609a247e41a403"
FREEZE_CENSUS = {"distinct": 368, "development": 335, "held_out": 33}
FREEZE_STRATA = {  # (development, held out) per freeze v2 section 2
    "funerary": (223, 16),
    "royal_temple": (41, 10),
    "document": (42, 5),
    "graffito": (22, 2),
    "other": (7, 0),
}
EXPORT_FIELDS = [
    "pattern", "group_id", "genre", "stratum", "inscription_id", "rem",
    "duplicate_group_rows", "within_text_count", "site_raw", "site_group",
    "kind_by", "source", "source_reference", "edition_number",
    "source_page_url", "pinned_apparatus_url", "open_reading_key",
    "licence", "open_text", "original_text_std", "original_uncertain_count",
    "apparatus_flag", "template_cluster", "partition", "text_sha256",
]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def text_sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def is_held_out(text):
    return int(text_sha256(text), 16) % 10 == 0


def stratum_of(kind):
    k = (kind or "").lower()
    if "funerary" in k:
        return "funerary"
    if "royal" in k or "temple" in k:
        return "royal_temple"
    if any(w in k for w in ("ostracon", "papyrus", "wood", "vessel")):
        return "document"
    if "graffit" in k:
        return "graffito"
    return "other"


GENRE_TO_STRATUM = {
    "royal_temple": "royal_temple",
    "document": "document",
    "graffito": "graffito",
    "unknown": "other",
    "funerary": "funerary",
}


def fail(msg):
    print(f"BUILD REFUSED: {msg}", file=sys.stderr)
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--occurrences", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--counts-out", required=True)
    args = ap.parse_args()

    if sha256_file(args.corpus) != CORPUS_SHA256:
        return fail("corpus file does not match the filed SHA-256 pin")
    if sha256_file(args.occurrences) != OCC_SHA256:
        return fail("occurrence workbook does not match the filed SHA-256 pin")

    with open(args.corpus, encoding="utf-8") as f:
        corpus_rows = [json.loads(l) for l in f if l.strip()]

    # Freeze v2 basis: distinct texts, exact dedup of the `text` field;
    # genre of a text is the kind of its first occurrence.
    first_kind = {}
    for r in corpus_rows:
        t = r.get("text")
        if t is not None and t not in first_kind:
            first_kind[t] = r.get("kind")
    basis = set(first_kind)
    dev = {t for t in basis if not is_held_out(t)}
    held = basis - dev
    if len(basis) != FREEZE_CENSUS["distinct"] or len(dev) != FREEZE_CENSUS["development"] \
            or len(held) != FREEZE_CENSUS["held_out"]:
        return fail(f"freeze census does not reproduce: {len(basis)}/{len(dev)}/{len(held)}")
    strata = Counter()
    for t in basis:
        strata[(stratum_of(first_kind[t]), "held" if t in held else "dev")] += 1
    for name, (d, h) in FREEZE_STRATA.items():
        if strata[(name, "dev")] != d or strata[(name, "held")] != h:
            return fail(f"freeze strata do not reproduce for {name}: "
                        f"{strata[(name, 'dev')]}/{strata[(name, 'held')]} vs filed {d}/{h}")

    by_key = {}
    for r in corpus_rows:
        if r.get("open_reading"):
            if r["open_reading"] in by_key:
                return fail(f"open_reading key not unique in corpus: {r['open_reading']}")
            by_key[r["open_reading"]] = r

    with open(args.occurrences, encoding="utf-8", newline="") as f:
        occ = list(csv.DictReader(f))

    counts = Counter()
    exported = []
    stratum_disagreements = 0
    for o in occ:
        scope = "funerary" if o["genre"] == "funerary" else "nonfunerary"
        row = by_key.get(o["open_reading_key"])
        if row is None:
            counts[(scope, "no_corpus_row")] += 1
            continue
        if row.get("text") is not None and row["text"] != o["open_text"]:
            return fail(f"occurrence text disagrees with corpus text for {o['open_reading_key']}")
        t = o["open_text"]
        if t not in basis:
            counts[(scope, "outside_basis")] += 1
            continue
        if t in held:
            counts[(scope, "held_out")] += 1
            continue
        counts[(scope, "development")] += 1
        if scope == "funerary":
            continue
        stratum = stratum_of(first_kind[t])
        if GENRE_TO_STRATUM.get(o["genre"]) != stratum:
            stratum_disagreements += 1
        out = {k: o[k] for k in EXPORT_FIELDS if k in o}
        out["stratum"] = stratum
        out["partition"] = "development"
        out["text_sha256"] = text_sha256(t)
        exported.append(out)

    # Leakage assertions on the artifact itself.
    for out in exported:
        assert out["open_text"] in dev and out["open_text"] not in held
        assert out["genre"] != "funerary"
        assert int(out["text_sha256"], 16) % 10 != 0

    total = len(occ)
    accounted = sum(counts.values())
    if accounted != total:
        return fail(f"census does not close: {accounted} accounted of {total}")

    with open(args.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=EXPORT_FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(exported)

    summary = {
        "source_workbook_rows": total,
        "exported_rows": len(exported),
        "exported_text_groups": len({o["group_id"] for o in exported}),
        "exported_patterns": len({o["pattern"] for o in exported}),
        "exported_inscriptions_rem": len({o["rem"] for o in exported}),
        "exclusions": {
            "funerary_scope": {
                "development": counts[("funerary", "development")],
                "held_out": counts[("funerary", "held_out")],
                "outside_basis": counts[("funerary", "outside_basis")],
                "no_corpus_row": counts[("funerary", "no_corpus_row")],
            },
            "nonfunerary_held_out": counts[("nonfunerary", "held_out")],
            "nonfunerary_outside_basis": counts[("nonfunerary", "outside_basis")],
            "nonfunerary_no_corpus_row": counts[("nonfunerary", "no_corpus_row")],
        },
        "genre_stratum_disagreements": stratum_disagreements,
        "freeze_census_reproduced": FREEZE_CENSUS,
        "freeze_strata_reproduced": {k: list(v) for k, v in FREEZE_STRATA.items()},
    }
    with open(args.counts_out, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=1, sort_keys=True)
        f.write("\n")
    print(json.dumps(summary, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
