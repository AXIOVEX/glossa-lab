#!/usr/bin/env python3
"""Spec 113 Channel 2 re-registration - site-normalisation table builder.

Builds the frozen site-normalisation table from the W2 metadata join
of record (glossa-custody/spec113/channel2-join-2026-11-28/
metadata-join.json, SHA-256 8a86aad5...). Every distinct raw
provenance string in the join receives exactly one row: raw string,
normalised site, the rule that produced it, and a note sourcing the
decision. Rules (filed in records/channel2-reregistration-2026-11-28.md
before any re-run):

  R1 head-of-string: the site named before the first comma of the
     published provenance string, verbatim (sub-site qualifiers -
     cemetery, tomb, temple, building, collection notes - are
     stripped by the rule, not by judgement per string).
  R2 parenthetical alias governs: the string itself gives the site
     in parentheses behind a modern/administrative head.
  R3 city alias: "Meroe City" is the city site of Meroe.
  R4 spelling variant: "Dakkah" is the join's variant spelling of
     Dakka, attested in the same strings.
  R5 hearsay stated site: a "said to be from X" string maps to X,
     flagged hearsay in the note.
  R6 no site of record: purchase strings (which state the
     find-place is not known), provenance-unknown / not-stated
     strings, and the join's "(none)" carry no site.

Output: custody channel2-normalisation-2026-11-28/
site-normalisation-table.json + manifest.json. Frozen on creation;
the re-registration harness reads it by hash.
"""
import hashlib, json, os

BASE = "/home/tpierson/.syncyard/worktrees/glossa"
JOIN = f"{BASE}/glossa-custody/spec113/channel2-join-2026-11-28/metadata-join.json"
OUT = f"{BASE}/glossa-custody/spec113/channel2-normalisation-2026-11-28"

SPECIAL = {
    "Wadi Halfa (Buhen), left bank below the Second Cataract, the southern of the two Egyptian temples of Horus of Buhen":
        ("Buhen", "R2", "head is the modern town; the string itself names the site in parentheses"),
    "Napata (Gebel Barkal or Merawi: the squeeze is marked Barkal, L., D. gives Merawi); now Berlin Inv. 2258":
        ("Gebel Barkal", "R2", "the string itself gives Gebel Barkal first among its aliases for Napata; Merawi alternative noted, not chosen silently"),
    "Adaye (Sedeinga), necropolis west of the temple (Lepsius); Berlin Inv. 2267":
        ("Sedeinga", "R2", "the string itself names Sedeinga in parentheses"),
    "Adaye (Sedeinga), necropolis west of the temple (Lepsius)":
        ("Sedeinga", "R2", "the string itself names Sedeinga in parentheses"),
    "Dakkah (from W. E. Crum)":
        ("Dakka", "R4", "variant spelling of Dakka, the spelling of the join's other Dakka strings"),
    "Said to be from Dakka (information from Budge); the BM Guide says \"from the Sudan (?)\"":
        ("Dakka", "R5", "hearsay provenance; mapped to the stated site and flagged, not treated as certain"),
    "(none)":
        ("(no site of record)", "R6", "the join carries no site for this text"),
    "Provenance not stated (Griffith links the names to the royal trio of the Lion temple at Naga); Moscow, formerly Golenischeff collection; read from the late owner's photograph":
        ("(no site of record)", "R6", "provenance not stated; Griffith's onomastic link to Naga is an editorial inference, not a provenance, and does not govern"),
    "Provenance unknown (obtained a few years before 1912 in Cairo); Louvre; read from a cast sent by M. Bénédite":
        ("(no site of record)", "R6", "provenance unknown on the string's face; Cairo is the place of obtaining, not the find-place"),
    "Provenance not stated; Römisches Museum, Hildesheim (marked as given by J. Dümichen); cast in the Berlin Museum, G. 392":
        ("(no site of record)", "R6", "provenance not stated on the string's face"),
    "Purchased by Borchardt at Luxor (with nos. 135, 136); find-place not known":
        ("(no site of record)", "R6", "the string states the find-place is not known; Luxor is the place of purchase"),
    "Purchased with no. 134 (Borchardt, Luxor)":
        ("(no site of record)", "R6", "purchase string in the Borchardt/Luxor group whose head string states the find-place is not known"),
    "Purchased with nos. 134, 135 (Borchardt, Luxor)":
        ("(no site of record)", "R6", "purchase string in the Borchardt/Luxor group whose head string states the find-place is not known"),
    "Purchased by Schäfer at Aswan, 1909":
        ("(no site of record)", "R6", "purchase string; Aswan is the place of purchase, no find-place stated"),
}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    join = json.load(open(JOIN, encoding="utf-8"))
    raws = sorted({r["site"] for r in join})
    rows = []
    for raw in raws:
        if raw in SPECIAL:
            norm, rule, note = SPECIAL[raw]
        elif raw.startswith("Meroe City"):
            norm, rule, note = "Meroe", "R3", "Meroe City is the city site of Meroe (Begrawiya); the string's own head names it as Meroe's city"
        else:
            norm = raw.split(",", 1)[0].strip()
            rule, note = "R1", "site named before the first comma of the published provenance string, verbatim; sub-site qualifiers after the comma are stripped by the rule"
        rows.append({"raw": raw, "normalised": norm, "rule": rule, "note": note})
    os.makedirs(OUT, exist_ok=True)
    table = {"built": "2026-11-28",
             "workstream": "Spec 113 Channel 2 re-registration (site-normalisation table)",
             "source_join": {"path": "glossa-custody/spec113/channel2-join-2026-11-28/metadata-join.json",
                             "sha256": sha256(JOIN)},
             "distinct_raw_strings": len(rows),
             "distinct_normalised_sites": len({r["normalised"] for r in rows}),
             "rows": rows}
    with open(f"{OUT}/site-normalisation-table.json", "w", encoding="utf-8") as fh:
        json.dump(table, fh, ensure_ascii=False, indent=1, sort_keys=True)
    manifest = {"built": "2026-11-28",
                "outputs": {"site-normalisation-table.json": sha256(f"{OUT}/site-normalisation-table.json")}}
    with open(f"{OUT}/manifest.json", "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1, sort_keys=True)
    print(json.dumps({"distinct_raw": len(rows),
                      "distinct_normalised": table["distinct_normalised_sites"],
                      "table_sha256": manifest["outputs"]["site-normalisation-table.json"]},
                     indent=1))

if __name__ == "__main__":
    main()
