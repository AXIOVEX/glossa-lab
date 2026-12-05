#!/usr/bin/env python3
"""Verify the ICS 196 corpus amendment of 2026-12-04.

Usage: verify_ics196.py PRE_AMENDMENT_CORPUS_JSON AMENDED_CORPUS_JSON

Asserts, mechanically:
- the pre-amendment object hashes to its pin of record
  (2954283d...d23597) and the amended object to the pin stated on the
  amendment record's face (passed implicitly: printed for the record);
- the ICS 196 entry's amended profile is 9 segments with length vector
  [2, 3, 12, 6, 10, 7, 7, 2, 5] and 54 signs;
- the flattened sign sequence is identical pre/post except at position 9,
  where the pre-amendment token '[sa]' becomes 'sa';
- no boundary stands after positions 10 or 14 in the amended entry, and
  the -i signs at positions 10 and 14 are internal to the merged segment;
- 'se' remains segment-final at positions 23, 33, 40 in both objects;
- the ground-truth correspondences name the same segment strings in both
  objects, at indices 6 and 7 pre-amendment and 4 and 5 post-amendment;
- the other five records are unchanged (parsed equality);
- the amended header carries version 1.2.0 and the dated amendment entry
  in its corrected field.
Exits 0 only if every assertion holds."""
import hashlib
import json
import sys

PRE_PIN = "2954283d6250803d25c98679174e2e534cb7a2c11e57b10711f9873198d23597"
EXPECTED_VECTOR = [2, 3, 12, 6, 10, 7, 7, 2, 5]
PRE_VECTOR = [2, 3, 5, 4, 3, 6, 10, 7, 7, 2, 5]


def load(path):
    raw = open(path, encoding="utf-8").read()
    return raw, json.loads(raw)


def entry(doc, ins_id):
    return next(i for i in doc["inscriptions"] if i["id"] == ins_id)


def segments(ins):
    out = []
    for line in ins["eteocypriot_lines"]:
        out.extend(line["segments"])
    return out


def flatten(ins):
    return [tok for seg in segments(ins) for tok in seg]


def boundary_positions(ins):
    """1-based flattened positions after which a segment boundary stands."""
    out, pos = [], 0
    segs = segments(ins)
    for seg in segs[:-1]:
        pos += len(seg)
        out.append(pos)
    return out


def segment_final_positions(ins):
    return set(boundary_positions(ins)) | {len(flatten(ins))}


def main():
    pre_raw, pre = load(sys.argv[1])
    post_raw, post = load(sys.argv[2])

    pre_pin = hashlib.sha256(pre_raw.encode("utf-8")).hexdigest()
    assert pre_pin == PRE_PIN, f"pre pin mismatch: {pre_pin}"
    post_pin = hashlib.sha256(post_raw.encode("utf-8")).hexdigest()
    print("pre-amendment pin :", pre_pin)
    print("amended pin       :", post_pin)

    pre196, post196 = entry(pre, "ICS196"), entry(post, "ICS196")

    pre_vec = [len(s) for s in segments(pre196)]
    post_vec = [len(s) for s in segments(post196)]
    assert pre_vec == PRE_VECTOR, pre_vec
    assert post_vec == EXPECTED_VECTOR, post_vec
    print("segment vectors   : pre", pre_vec, "-> post", post_vec)

    pre_flat, post_flat = flatten(pre196), flatten(post196)
    assert len(pre_flat) == len(post_flat) == 54
    diffs = [(i + 1, a, b) for i, (a, b) in enumerate(zip(pre_flat, post_flat)) if a != b]
    assert diffs == [(9, "[sa]", "sa")], diffs
    print("sign-sequence diff: position 9 only, '[sa]' -> 'sa'; 54 signs both")

    b = boundary_positions(post196)
    assert 10 not in b and 14 not in b, b
    finals = segment_final_positions(post196)
    assert 10 not in finals and 14 not in finals
    assert post_flat[9] == "i" and post_flat[13] == "i"
    print("boundaries        : none after positions 10 or 14; both -i signs internal")

    pre_finals = segment_final_positions(pre196)
    for p in (23, 33, 40):
        assert post_flat[p - 1] == "se" and p in finals and p in pre_finals
    print("-se side          : se segment-final at 23, 33, 40 in both objects")

    pre_c = {c["eteocypriot_segment"]: c["eteocypriot_segment_index"]
             for c in pre196["ground_truth_correspondences"]}
    post_c = {c["eteocypriot_segment"]: c["eteocypriot_segment_index"]
              for c in post196["ground_truth_correspondences"]}
    assert pre_c == {"a-ri-si-to-no-se": 6, "a-ra-to-wa-na-ka-so-ko-o-se": 7}, pre_c
    assert post_c == {"a-ri-si-to-no-se": 4, "a-ra-to-wa-na-ka-so-ko-o-se": 5}, post_c
    post_segs = segments(post196)
    for string, idx in post_c.items():
        assert "-".join(post_segs[idx - 1]) == string
    print("correspondences   : same strings; indices 6,7 -> 4,5; locators resolve")

    for ins_id in ("ANDROKLES-A", "ANDROKLES-B", "ICS217", "ICS194-195", "ICS193"):
        assert entry(pre, ins_id) == entry(post, ins_id), ins_id
    print("other records     : all five unchanged (parsed equality)")

    assert post["version"] == "1.2.0"
    assert "2026-12-04 (corpus amendment" in post["corrected"]
    print("header            : version 1.2.0; corrected field carries the amendment")
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
