#!/usr/bin/env python3
"""Spec 113 Channel 2 RE-REGISTRATION - preflight under the
site-normalisation design.

Design filed in records/channel2-reregistration-2026-11-28.md BEFORE
the run; the harness refuses the preflight without --design-pin.
The ONLY change from the first registration (records/
w2-context-harness.py) is the site field: F2 is computed over the
normalised sites of the frozen site-normalisation table (custody
channel2-normalisation-2026-11-28, SHA-256 bb5a3be4...), read by
hash. Join, control set C (Class B invocation tokens woSi and
Soreyi/aSoreyi), reconstruction M (kind funerary), object rule, and
floors F1 >= 0.90, F2 TVD <= 0.15, F3 TVD <= 0.20 are the first
registration's, unchanged. No corpus candidate is scored; the Otten
corpus is not read.
"""
import argparse, collections, hashlib, json, os, re, sys

BASE = "/home/tpierson/.syncyard/worktrees/glossa"
KOV = f"{BASE}/kovetsky-src/data/inscriptions.jsonl"
TABLE = f"{BASE}/glossa-custody/spec113/channel2-normalisation-2026-11-28/site-normalisation-table.json"
TABLE_SHA = "bb5a3be4be4c868cb554fb1c68ad4c9164c8f216cab2dbb8b035cd5c0eace650"
OUT = f"{BASE}/glossa-custody/spec113/channel2-reregistration-preflight-output.json"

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

def build(norm_map):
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
        raw_site = r.get("site") or "(none)"
        table.append({"rem": r.get("id"), "site_raw": raw_site,
                      "site": norm_map[raw_site],
                      "kind": r.get("kind") or "not known",
                      "object_bucket": object_bucket(pref.get("object")),
                      "text": t})
    return table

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
    coverage = sum(1 for r in control if r["kind"] == "funerary") / len(control)
    site_c, site_c_counts = dist(control, "site")
    site_m, site_m_counts = dist(meta, "site")
    obj_c, obj_c_counts = dist(control, "object_bucket")
    obj_m, obj_m_counts = dist(meta, "object_bucket")
    return {"control_texts": len(control), "metadata_population": len(meta),
            "coverage": coverage,
            "site_tvd_normalised": tvd(site_c, site_m),
            "object_tvd": tvd(obj_c, obj_m),
            "control_site_counts": site_c_counts, "meta_site_counts": site_m_counts,
            "control_object_counts": obj_c_counts, "meta_object_counts": obj_m_counts}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-preflight", action="store_true")
    ap.add_argument("--design-pin", default="")
    a = ap.parse_args()
    if not a.run_preflight or not a.design_pin:
        print("REFUSED: preflight requires --run-preflight and the filed design pin")
        sys.exit(2)
    if sha256(TABLE) != TABLE_SHA:
        print("REFUSED: normalisation table hash does not match the filed pin")
        sys.exit(2)
    tbl = json.load(open(TABLE, encoding="utf-8"))
    norm_map = {row["raw"]: row["normalised"] for row in tbl["rows"]}
    table = build(norm_map)
    result = {"workstream": "Spec 113 Channel 2 re-registration preflight",
              "design_pin_supplied": a.design_pin,
              "normalisation_table_sha256": TABLE_SHA,
              "kovetsky_inscriptions_sha256": sha256(KOV),
              "preflight": preflight(table)}
    pf = result["preflight"]
    result["floors"] = {"F1_coverage": ">= 0.90", "F2_site_tvd": "<= 0.15", "F3_object_tvd": "<= 0.20"}
    result["F1_pass"] = pf["coverage"] >= 0.90
    result["F2_pass"] = pf["site_tvd_normalised"] <= 0.15
    result["F3_pass"] = pf["object_tvd"] <= 0.20
    result["verdict"] = "PASS" if (result["F1_pass"] and result["F2_pass"] and result["F3_pass"]) else "FAIL"
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps(result, ensure_ascii=False, indent=1, sort_keys=True))
