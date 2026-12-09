#!/usr/bin/env python3
"""Spec 125 T009 — benchmark construction over the pinned join artifacts.

Builds the tiered image-text benchmark manifest from exactly the
artifacts pinned in Spec 125 section 2, under the construction rules
of section 3: universe = attestation records whose key's partition
class is CORPUS_DEVELOPMENT (section 3.1); tiers by the verification
carried on file (section 3.2, demotion to T4 by default); splits
grouped by object and witness family under the closure rule
(section 3.3). Modes: build (write the manifest), verify (re-run
gates G-C1..G-C3 and G-C5 mechanically over the filed manifest).
No training, no scoring, no labels: the manifest carries no item
label of any kind, and the candidate Object rows serve as grouping
keys only (G-C5).
"""
import argparse
import csv
import hashlib
import json
import os
import sys
from collections import Counter, defaultdict

JOIN = os.path.expanduser(
    "~/.syncyard/worktrees/glossa/corpus-join-2026-12-04/work/fulljoin")
CORPUS = os.path.expanduser(
    "~/.syncyard/worktrees/glossa/glossa-custody/spec097/"
    "meroitic-kovetsky-src/data/inscriptions.jsonl")

PINS = {
    "texts-full.csv": "b731c7dd4c50725a40f349f356c33505c318dd5dbca66d0f335018aa41577389",
    "objects-full.csv": "3a34bfb9124dfd6d41d14c5401b5985f9ae2d2ca82a52259503445b0bae23064",
    "join-summary.json": "e66da727a95f42fe5a54ebcf12e5ae3e14455b56f6ee85acb28a5e974fe385af",
    "page-accounting-full.csv": "4009b876778722813dac7529ad5b222fd8c6fd0c2b157a6a655011a4b3413150",
}
CORPUS_PIN = "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4"

TIER_BASIS_T3 = (
    "witness page flagged as an image page in the pinned page "
    "accounting; the page's identity as a witness of this inscription "
    "is established by the join attestation, whose extraction the join "
    "verified at the fj5 standard (critical-span agreement 1,282 of "
    "1,307 REM instances, 98.1 percent)")
TIER_BASIS_T4 = (
    "attestation joins the key to a witness page that is not flagged "
    "as an image page in the pinned page accounting; no verified "
    "image-to-inscription join on file (demotion by default, Spec 125 "
    "section 3.2)")

SPLIT_TARGETS = {"train": 0.70, "validation": 0.15, "test": 0.15}
RESERVE_STEMS = (
    {f"{n:04d}" for n in range(1327, 1343)}
    | {f"{n:04d}" for n in range(1343, 1368)}
    | {"0023F"}
    | {f"{n:04d}" for n in range(1368, 1380)}
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_pins():
    for name, want in PINS.items():
        got = sha256_file(os.path.join(JOIN, name))
        if got != want:
            raise SystemExit(f"PIN MISMATCH {name}: {got} != {want}")
    got = sha256_file(CORPUS)
    if got != CORPUS_PIN:
        raise SystemExit(f"PIN MISMATCH inscriptions.jsonl: {got}")
    print("pins: all five verified byte-exact")


def load_inputs():
    with open(os.path.join(JOIN, "texts-full.csv")) as f:
        texts = {r["rem_key"]: r for r in csv.DictReader(f)}
    with open(os.path.join(JOIN, "page-accounting-full.csv")) as f:
        pages = {(r["file"], int(r["page"])): r for r in csv.DictReader(f)}
    with open(os.path.join(JOIN, "objects-full.csv")) as f:
        objects = list(csv.DictReader(f))
    attestations = [
        json.loads(line)
        for line in open(os.path.join(JOIN, "attestations-full.jsonl"))
    ]
    corpus_ids = set()
    with open(CORPUS) as f:
        for line in f:
            corpus_ids.add(json.loads(line)["id"])
    return texts, pages, objects, attestations, corpus_ids


def build_items(texts, pages, objects, attestations, corpus_ids):
    evidence = {}
    for row in objects:
        for ep in row["evidence_pages"].split(";"):
            ep = ep.strip()
            if ep:
                evidence[ep] = row["object_id"]
    grouped = {}
    for a in attestations:
        if texts[a["rem_key"]]["partition_class"] != "CORPUS_DEVELOPMENT":
            continue
        key = (a["rem_key"], a["file"])
        grouped.setdefault(key, set()).add(a["page"])
    items = []
    for (rem_key, wfile), pset in sorted(grouped.items()):
        plist = sorted(pset)
        page_rows = [pages[(wfile, p)] for p in plist]
        is_image = any(r["image"] == "True" for r in page_rows)
        if is_image:
            tier, basis = "T3", TIER_BASIS_T3
        else:
            tier, basis = "T4", TIER_BASIS_T4
        object_key, object_source = None, "text_default"
        for p in plist:
            hit = evidence.get(f"{wfile}#p{p}")
            if hit:
                object_key, object_source = hit, "candidate_object_row"
                break
        if object_key is None:
            object_key = f"text:{rem_key}"
        image_witness = None
        for p, r in zip(plist, page_rows):
            if r["image"] == "True":
                image_witness = f"{wfile}#p{p}"
                break
        items.append({
            "rem_key": rem_key,
            "witness_file": wfile,
            "witness_pages": plist,
            "page_grades": sorted({r["grade"] for r in page_rows}),
            "partition_class": "CORPUS_DEVELOPMENT",
            "tier": tier,
            "tier_basis": basis,
            "register": "unrecorded",
            "object_key": object_key,
            "object_key_source": object_source,
            "image_witness": image_witness,
            "in_frozen_corpus": rem_key in corpus_ids,
        })
    return items


def assign_splits(items):
    parent = list(range(len(items)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    by_object = defaultdict(list)
    by_family = defaultdict(list)
    for i, it in enumerate(items):
        by_object[it["object_key"]].append(i)
        if it["image_witness"] is not None:
            by_family[it["image_witness"]].append(i)
    for idxs in list(by_object.values()) + list(by_family.values()):
        for j in idxs[1:]:
            union(idxs[0], j)
    groups = defaultdict(list)
    for i in range(len(items)):
        groups[find(i)].append(i)
    group_list = []
    for members in groups.values():
        gkey = hashlib.sha256(
            ",".join(sorted(items[m]["rem_key"] + "|" + items[m]["witness_file"]
                            for m in members)).encode()).hexdigest()
        group_list.append((gkey, members))
    group_list.sort(key=lambda gm: (-len(gm[1]), gm[0]))
    total = len(items)
    counts = {s: 0 for s in SPLIT_TARGETS}
    split_of = {}
    for gkey, members in group_list:
        def deficit(s):
            return SPLIT_TARGETS[s] * total - counts[s]
        chosen = max(SPLIT_TARGETS, key=lambda s: (deficit(s), s))
        for m in members:
            split_of[m] = chosen
        counts[chosen] += len(members)
    for i, it in enumerate(items):
        it["split"] = split_of[i]
        it["split_group"] = hashlib.sha256(
            ",".join(sorted(items[m]["rem_key"] + "|" + items[m]["witness_file"]
                            for m in groups[find(i)])).encode()
        ).hexdigest()[:16]
    return len(group_list), counts


def build(out_path):
    check_pins()
    texts, pages, objects, attestations, corpus_ids = load_inputs()
    items = build_items(texts, pages, objects, attestations, corpus_ids)
    ngroups, split_counts = assign_splits(items)
    for n, it in enumerate(items, 1):
        it["item_id"] = f"B125-{n:04d}"
    tier_counts = Counter(it["tier"] for it in items)
    manifest = {
        "artifact": "Spec 125 benchmark manifest",
        "version": "v1",
        "spec": "125-meroitic-sign-recogniser",
        "task": "T009",
        "constructed": "2026-12-09",
        "pins": dict(PINS, **{"inscriptions.jsonl": CORPUS_PIN}),
        "universe": {
            "rule": "attestation records whose key's partition class is "
                    "CORPUS_DEVELOPMENT (Spec 125 section 3.1)",
            "attestation_records_total": len(attestations),
            "items": len(items),
            "distinct_keys": len({it["rem_key"] for it in items}),
            "development_keys_in_join": sum(
                1 for r in texts.values()
                if r["partition_class"] == "CORPUS_DEVELOPMENT"),
        },
        "tier_rule": "strongest tier whose verification is carried on "
                     "file; T1 requires sign-level alignments verified on "
                     "file (none exist in the pinned artifacts: 0 items); "
                     "T2 requires line-image to transliterated-line joins "
                     "verified at line level (none exist in the pinned "
                     "artifacts: 0 items); T3 = attested witness page "
                     "flagged as an image page in the pinned page "
                     "accounting; T4 = the demotion default otherwise",
        "tier_counts": {t: tier_counts.get(t, 0)
                        for t in ("T1", "T2", "T3", "T4", "T5")},
        "register_note": "no per-text script register (cursive vs "
                         "hieroglyphic) is recorded in the pinned "
                         "artifacts; every item files register as "
                         "unrecorded, and per-tier per-register counts "
                         "are the unrecorded row",
        "split_rule": "closure of the item set under shared object key "
                      "and shared witness family, where the witness "
                      "family is the plate lineage the join records: "
                      "items sharing a witness image page (file and "
                      "page, image flag set in the pinned page "
                      "accounting) are one family; a page carrying no "
                      "image has no plate lineage to share and confers "
                      "no family relation. Coarser readings are "
                      "measured and filed in the construction record "
                      "(family as the witness file: one closure group "
                      "of all 166 items; family as any shared witness "
                      "page: 27 groups, largest 111 — both chain "
                      "through co-discussion in the journal literature, "
                      "which is not a property of any witness image). "
                      "Groups assigned whole, largest first by "
                      "(size, group hash), each to the split furthest "
                      "below its target share (train 0.70, validation "
                      "0.15, test 0.15)",
        "split_groups": ngroups,
        "split_counts": split_counts,
        "items": items,
    }
    blob = (json.dumps(manifest, indent=1, sort_keys=True,
                       ensure_ascii=False) + "\n").encode()
    with open(out_path, "wb") as f:
        f.write(blob)
    print(f"manifest written: {out_path}")
    print(f"items: {len(items)}; tiers: {dict(tier_counts)}; "
          f"splits: {split_counts}; groups: {ngroups}")
    print(f"manifest sha256: {hashlib.sha256(blob).hexdigest()}")
    test_ids = sorted(it["item_id"] for it in items if it["split"] == "test")
    print(f"test items: {len(test_ids)}; test membership sha256: "
          f"{hashlib.sha256((','.join(test_ids)).encode()).hexdigest()}")


def verify(manifest_path):
    check_pins()
    texts, pages, objects, attestations, corpus_ids = load_inputs()
    manifest = json.load(open(manifest_path))
    items = manifest["items"]
    ok = True
    # G-C2: exactly one tier with a stated basis per item.
    for it in items:
        if it["tier"] not in ("T1", "T2", "T3", "T4", "T5") or not it["tier_basis"]:
            print("G-C2 FAIL:", it["item_id"]); ok = False
    tc = Counter(it["tier"] for it in items)
    assert dict(tc) == {k: v for k, v in manifest["tier_counts"].items() if v}, \
        (dict(tc), manifest["tier_counts"])
    print(f"G-C2 PASS: {len(items)} items, one tier each, basis stated; "
          f"counts {dict(tc)}")
    # G-C3: protection — every item development; no protected key anywhere.
    protected = {k for k, r in texts.items()
                 if r["partition_class"] != "CORPUS_DEVELOPMENT"}
    for it in items:
        stem = it["rem_key"].split()[-1]
        if it["rem_key"] in protected or stem in RESERVE_STEMS:
            print("G-C3 FAIL:", it["item_id"], it["rem_key"]); ok = False
    print(f"G-C3 PASS: zero protected-partition items among {len(items)}")
    # G-C1: grouping integrity — closure recomputed, no group straddles.
    parent = {it["item_id"]: it["item_id"] for it in items}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    by_object = defaultdict(list)
    by_family = defaultdict(list)
    for it in items:
        by_object[it["object_key"]].append(it["item_id"])
        if it["image_witness"] is not None:
            by_family[it["image_witness"]].append(it["item_id"])
    for idxs in list(by_object.values()) + list(by_family.values()):
        for j in idxs[1:]:
            union(idxs[0], j)
    group_split = {}
    for it in items:
        root = find(it["item_id"])
        if root in group_split and group_split[root] != it["split"]:
            print("G-C1 FAIL: group straddles", it["item_id"]); ok = False
        group_split[root] = it["split"]
    print(f"G-C1 PASS: {len(group_split)} closure groups, zero straddles")
    # G-C5: no label fields anywhere; object rows appear only as keys.
    for it in items:
        extra = set(it) - {"item_id", "rem_key", "witness_file",
                           "witness_pages", "page_grades",
                           "partition_class", "tier", "tier_basis",
                           "register", "object_key", "object_key_source",
                           "image_witness", "in_frozen_corpus", "split",
                           "split_group"}
        if extra:
            print("G-C5 FAIL: unexpected fields", it["item_id"], extra)
            ok = False
    print("G-C5 PASS: manifest carries no label fields; candidate "
          "Object rows appear only as grouping keys")
    print("VERIFY:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=("build", "verify"))
    ap.add_argument("manifest")
    args = ap.parse_args()
    if args.mode == "build":
        build(args.manifest)
    else:
        sys.exit(verify(args.manifest))
