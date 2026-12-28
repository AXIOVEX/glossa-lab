#!/usr/bin/env python3
"""Spec 102 — merged Rilly 2010 capture manifest builder (2026-12-28).

Builds the merged capture manifest (HP set + phone set) for Claude Rilly,
*Le meroïtique et sa famille linguistique* (Peeters 2010): one row per book
unit (front cover, back cover, spine, 2 unnumbered front leaves, printed
1-556, 2 post-556 leaves, plus 4 phone front-matter slot rows), naming the
capture of record (set, file, SHA-256, quality standing) and the fallback
capture where one exists.

Sources (all custody, tower-compute):
- HP set:  glossa-run/rilly-hp-2026-12-27/ (audit/audit.csv, audit/img-*.jpg,
  gaps/g-*.jpg, quality/q-*.jpg) — the feeder audit of 2026-12-27 and the
  edition assembly scripts assemble_fr.py / assemble_fr_v2.py, whose page
  sequence this builder encodes.
- Phone set: glossa-run/live-scan-2026-12-23/raw/ (215 files),
  live-scan-2026-12-23/verdicts.jsonl (checker metrics), and the complete
  phone page log at completion-qa-2026-12-26/page-log.csv (215 rows,
  reconciled file-for-file on 2026-12-26).

Printed-page mapping for the HP feeder set (pdf_page = audit.csv row,
img index = pdf_page - 1), from the audit's folio reconstruction and the
assembly scripts: pdf 1 = front cover; pdf 2 = back cover; pdf 3-4 =
unnumbered front leaves; printed = pdf-4 for pdf 5..97 (printed 1..93);
gap-rescans g-001/g-002 = printed 94/95; printed = pdf-2 for pdf 98..258
(printed 96..256); g-004/g-005 = printed 257/258; printed = pdf for
pdf 259..407; g-007/g-008 = printed 408/409; printed = pdf+2 for
pdf 408..554 (printed 410..556); pdf 555-556 = post-556 leaves.
Retake swaps (600 dpi, of record): printed 10, 16, 43, 148, 160, 204,
376, 401 -> quality/q-000, q-001, q-002, q-003_r, q-004_r, q-005, q-006,
q-007 (retake confidences from the gap-closure record of 2026-12-27).
"""
import csv, hashlib, json, os, subprocess, sys

BASE = "/home/tpierson/.chronomesh/worktrees/glossa/glossa-run"
RILLY = os.path.join(BASE, "rilly-hp-2026-12-27")
RAW = os.path.join(BASE, "live-scan-2026-12-23")
OUT = sys.argv[1]

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def ocr_conf(path):
    """Mean word confidence, tesseract fra TSV — the audit's own method."""
    base = "/tmp/manifest_tsv_" + str(os.getpid())
    subprocess.run(["tesseract", path, base, "-l", "fra", "tsv"],
                   capture_output=True, timeout=300)
    words, confs = 0, []
    with open(base + ".tsv") as f:
        for row in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            try:
                c = float(row.get("conf", -1))
            except (TypeError, ValueError):
                continue
            if c >= 0 and (row.get("text") or "").strip():
                words += 1
                confs.append(c)
    os.remove(base + ".tsv")
    return words, (round(sum(confs) / len(confs), 1) if confs else 0.0)

# --- load sources -----------------------------------------------------------
audit = {}
with open(os.path.join(RILLY, "audit", "audit.csv")) as f:
    for row in csv.DictReader(f):
        audit[int(row["pdf_page"])] = (int(row["words"]), float(row["mean_conf"]))

verdicts = {}
with open(os.path.join(RAW, "verdicts.jsonl")) as f:
    for line in f:
        v = json.loads(line)
        verdicts[v["file"]] = v

phone_log = {}
with open(os.path.join(BASE, "completion-qa-2026-12-26", "page-log.csv")) as f:
    for row in csv.DictReader(f):
        phone_log[row["file_name"]] = row

def phone_fb(fname):
    """Fallback tuple for a phone capture file."""
    v = verdicts[fname]
    defect = phone_log[fname]["defect"].strip()
    q = f"phone capture; checker mean conf {v['mean_conf']}; {v['words']} words"
    if defect:
        q += f"; log defect: {defect}"
    return ("phone", fname, sha256(os.path.join(RAW, "raw", fname)), q)

rows = []
def add(unit, printed, srec, frec, sha, qual, fb=("", "", "", ""), sup=("", ""), notes=""):
    rows.append([unit, printed, srec, frec, sha, qual, fb[0], fb[1], fb[2], fb[3],
                 sup[0], sup[1], notes])

# --- covers -----------------------------------------------------------------
add("front-cover", "", "HP", "audit/img-000.jpg",
    sha256(f"{RILLY}/audit/img-000.jpg"),
    f"HP flatbed colour 300 dpi (pdf p.1); audit mean conf {audit[1][1]}",
    fb=phone_fb("rilly-2010-front-front-cover.jpg"))
add("back-cover", "", "HP", "audit/img-001.jpg",
    sha256(f"{RILLY}/audit/img-001.jpg"),
    f"HP flatbed colour 300 dpi (pdf p.2; edition places it last); audit mean conf {audit[2][1]}",
    fb=phone_fb("rilly-2010-front-back-cover.jpg"))
add("spine", "", "phone", "rilly-2010-front-spine.jpg",
    sha256(f"{RAW}/raw/rilly-2010-front-spine.jpg"),
    f"phone capture; checker mean conf {verdicts['rilly-2010-front-spine.jpg']['mean_conf']}",
    notes="No HP capture of the spine exists; the phone capture is of record.")

# --- unnumbered front leaves (pdf 3-4) --------------------------------------
for i, pdf in enumerate((3, 4), start=1):
    add(f"front-leaf-{i}", "", "HP", f"audit/img-{pdf-1:03d}.jpg",
        sha256(f"{RILLY}/audit/img-{pdf-1:03d}.jpg"),
        f"HP feeder 300 dpi (pdf p.{pdf}); audit reads 0 words, mean conf {audit[pdf][1]} (blank-appearing leaf)")

# --- printed pages ----------------------------------------------------------
RETAKE = {10: ("quality/q-000.jpg", 75.2), 16: ("quality/q-001.jpg", 68.8),
          43: ("quality/q-002.jpg", 42.6), 148: ("quality/q-003_r.jpg", 77.9),
          160: ("quality/q-004_r.jpg", 69.5), 204: ("quality/q-005.jpg", 75.6),
          376: ("quality/q-006.jpg", 82.5), 401: ("quality/q-007.jpg", 68.8)}
GAPS = {94: "gaps/g-001.jpg", 95: "gaps/g-002.jpg", 257: "gaps/g-004.jpg",
        258: "gaps/g-005.jpg", 408: "gaps/g-007.jpg", 409: "gaps/g-008.jpg"}
BLANKS = {9, 412, 530, 544}

def feeder_pdf(p):
    if p <= 93: return p + 4
    if p <= 256: return p + 2
    if p <= 407: return p
    return p - 2

gap_conf = {}
for p, rel in GAPS.items():
    w, c = ocr_conf(os.path.join(RILLY, rel))
    gap_conf[p] = (w, c)

for p in range(1, 557):
    fb = ("", "", "", "")
    pf = f"rilly-2010-p{p:04d}.jpg"
    if pf in verdicts:
        fb = phone_fb(pf)
    if p in GAPS:
        rel = GAPS[p]
        w, c = gap_conf[p]
        add("printed", str(p), "HP", rel, sha256(os.path.join(RILLY, rel)),
            f"HP gap-rescan 300 dpi (feeder double-feed loss, recovered 2026-12-27); "
            f"tesseract fra mean conf {c} over {w} words; continuity verified at capture",
            fb=fb, notes="Feeder set carries no image for this page (double-feed).")
        continue
    pdf = feeder_pdf(p)
    img = f"audit/img-{pdf-1:03d}.jpg"
    words, conf = audit[pdf]
    if p in RETAKE:
        rel, rconf = RETAKE[p]
        note = "Arrived rotated 180 degrees; rotated back; the _r file is of record." if p in (148, 160) else ""
        add("printed", str(p), "HP", rel, sha256(os.path.join(RILLY, rel)),
            f"HP retake 600 dpi of record; mean conf {rconf} (feeder {conf} superseded)",
            fb=fb, sup=(img, sha256(os.path.join(RILLY, img))), notes=note)
        continue
    qual = f"HP feeder 300 dpi (pdf p.{pdf}); audit mean conf {conf}; {words} words"
    if p in BLANKS:
        qual += "; verified blank page (image present, no text; not a missing page)"
    add("printed", str(p), "HP", img, sha256(os.path.join(RILLY, img)), qual, fb=fb)

# --- post-556 leaves (pdf 555-556) ------------------------------------------
for i, pdf in enumerate((555, 556), start=1):
    words, conf = audit[pdf]
    add(f"post-556-leaf-{i}", "", "HP", f"audit/img-{pdf-1:03d}.jpg",
        sha256(f"{RILLY}/audit/img-{pdf-1:03d}.jpg"),
        f"HP feeder 300 dpi (pdf p.{pdf}); audit mean conf {conf}; {words} words",
        notes="Unnumbered leaf after printed 556 (erratum/colophon area).")

# --- phone front-matter slot rows (no per-leaf HP assignment asserted) ------
for slot in ("title-page", "copyright-page", "table-of-contents", "erratum"):
    fname = f"rilly-2010-front-{slot}.jpg"
    v = verdicts[fname]
    defect = phone_log[fname]["defect"].strip()
    q = f"phone capture; checker mean conf {v['mean_conf']}; {v['words']} words"
    if defect:
        q += f"; log defect: {defect}"
    add(f"front:{slot}", "", "phone", fname, sha256(os.path.join(RAW, "raw", fname)), q,
        notes="Phone front-matter slot capture, retained as fallback record; "
              "the HP front leaves are of record for the book's front matter and "
              "no per-leaf assignment of this slot is asserted.")

cols = ["unit", "printed_page", "set_of_record", "file_of_record", "sha256_of_record",
        "quality_standing", "fallback_set", "fallback_file", "fallback_sha256",
        "fallback_quality", "superseded_file", "superseded_sha256", "notes"]
with open(OUT, "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(cols)
    w.writerows(rows)

print(f"rows: {len(rows)}")
print(f"printed rows: {sum(1 for r in rows if r[0] == 'printed')}")
print(f"rows with phone fallback: {sum(1 for r in rows if r[6] == 'phone')}")
print(f"gap confs: {gap_conf}")
# non-record captures, for the freeze record's accounting
for rel in ("gaps/g-000.jpg", "gaps/g-003.jpg", "gaps/g-006.jpg", "gaps/g-009.jpg"):
    print(f"dup {rel} {sha256(os.path.join(RILLY, rel))}")
print(f"edition pdf {sha256(os.path.join(RILLY, 'Rilly-2010-Meroitique-FR-edition-v1.pdf'))}")
