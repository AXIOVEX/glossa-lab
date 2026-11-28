#!/usr/bin/env python3
"""Spec 113 W2 - Channel 2 metadata join, control profile, preflight.

Join: from the pinned Kovetsky build (commit 145af083..., inscriptions
source SHA-256 1e91e3a0...), the per-distinct-text metadata table
(REM id, site, kind, object of the preferred reading) under the
exact-text deduplication of Spec 102 spec.md S3.6. Control set: the
Class B invocation-bearing distinct texts (tokens woSi and
Soreyi/aSoreyi in the build's transliteration; anchor inventory
freeze v1, slot B1). Preflight: floors registered in
records/w2-context-channel-registration-2026-11-28.md before the run;
the harness refuses the preflight without --design-pin. No corpus
candidate is scored; the Otten corpus is not read.
"""
import argparse, collections, hashlib, json, os, re, sys

BASE = "/home/tpierson/.syncyard/worktrees/glossa"
KOV = f"{BASE}/kovetsky-src/data/inscriptions.jsonl"
OUT = f"{BASE}/glossa-custody/spec113/channel2-join-2026-11-28"

OBJECT_RULES = [("altar", "altar"), ("stela", "stela"), ("stele", "stela"),
                ("tablet", "table"), ("table", "table"),
                ("statue", "statue"), ("sarcophag", "burial container"),
                ("coffin", "burial container")]

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def object_bucket(obj):
    if not obj:
        return "none"
    s = obj.lower()
    for key, bucket in OBJECT_RULES:
        if key in s:
            return bucket
    return "other"

def toks(text):
    return [w for w in re.split(r"[\s.]+", text) if w]

def build():
    rows = [json.loads(l) for l in open(KOV, encoding="utf-8")]
    seen = {}
    for r in rows:
        t = (r.get("text") or "").strip()
        if t and t not in seen:
            seen[t] = r
    table = []
    for t, r in sorted(seen.items(), key=lambda kv: kv[1].get("id", "")):
        readings = r.get("readings") or []
        pref = next((x for x in readings if x.get("key") == r.get("preferred")),
                    readings[0] if readings else {})
        table.append({"rem": r.get("id"), "site": r.get("site") or "(none)",
                      "kind": r.get("kind") or "not known",
                      "object": pref.get("object"),
                      "object_bucket": object_bucket(pref.get("object")),
                      "words": r.get("words"), "text": t})
    return table

def join(table):
    os.makedirs(OUT, exist_ok=True)
    public = [{k: v for k, v in row.items() if k != "text"} for row in table]
    with open(f"{OUT}/metadata-join.json", "w", encoding="utf-8") as fh:
        json.dump(public, fh, ensure_ascii=False, indent=1, sort_keys=True)
    manifest = {"assembled": "2026-11-28", "workstream": "Spec 113 W2 (Channel 2 metadata join)",
                "sources": {"kovetsky_inscriptions": {"path": "kovetsky-src/data/inscriptions.jsonl",
                                                       "sha256": sha256(KOV),
                                                       "commit": "145af083"}},
                "distinct_texts": len(table),
                "outputs": {"metadata-join.json": sha256(f"{OUT}/metadata-join.json")}}
    with open(f"{OUT}/manifest.json", "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1, sort_keys=True)
    return manifest

def dist(rows, key):
    c = collections.Counter(r[key] for r in rows)
    n = sum(c.values())
    return {k: v / n for k, v in c.items()}, dict(c)

def tvd(p, q):
    keys = set(p) | set(q)
    return 0.5 * sum(abs(p.get(k, 0) - q.get(k, 0)) for k in keys)

def preflight(table):
    control = [r for r in table
               if "woSi" in toks(r["text"]) and ("Soreyi" in toks(r["text"]) or "aSoreyi" in toks(r["text"]))]
    meta = [r for r in table if r["kind"] == "funerary"]
    cids = {r["rem"] for r in control}
    coverage = sum(1 for r in control if r["kind"] == "funerary") / len(control)
    site_c, site_c_counts = dist(control, "site")
    site_m, site_m_counts = dist(meta, "site")
    obj_c, obj_c_counts = dist(control, "object_bucket")
    obj_m, obj_m_counts = dist(meta, "object_bucket")
    return {"control_texts": len(control), "metadata_population": len(meta),
            "coverage": coverage,
            "site_tvd": tvd(site_c, site_m), "object_tvd": tvd(obj_c, obj_m),
            "control_site_counts": site_c_counts, "meta_site_counts": site_m_counts,
            "control_object_counts": obj_c_counts, "meta_object_counts": obj_m_counts,
            "control_kinds": dict(collections.Counter(r["kind"] for r in control))}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-preflight", action="store_true")
    ap.add_argument("--design-pin", default="")
    a = ap.parse_args()
    table = build()
    result = {"join": join(table)}
    if a.run_preflight:
        if not a.design_pin:
            print("REFUSED: preflight requires the filed design pin")
            sys.exit(2)
        result["design_pin_supplied"] = a.design_pin
        result["preflight"] = preflight(table)
    print(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True))
