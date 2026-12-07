#!/usr/bin/env python3
"""Spec 123 Stage A execution (T009), v2, 2026-12-07.

Independent expressibility adjudication over the frozen 40 gold anchors
against the lawfully sourced candidate supply of record, the
detection-rate exhibits of spec.md s6, the genre/stratum adjudication
of the 434 NEWLY ACQUIRED SEALED texts (metadata only, KC-6), and the
eligible-set freeze. Deterministic throughout: no randomness, no
timestamps in the results file, no candidate generated for any anchor
outside the registered exhibit machinery, no standing moved.

KC-2 first: every object of spec.md s2 is hashed and checked against
its pin before any adjudication runs; a mismatch aborts the stage.

v2 corrects the v1 attestation probe for the PR/AR/ST channels. The v1
probe required an anchor's form to occur as a whole token or as a
hyphen-delimited token prefix; verification of the v1 pass showed the
corpus of record writes several of these forms only inside
joined/suffixed tokens (stelowi, steli, sto), so v1 probed zero tokens
for six cells the 2026-12-04 audit had counted present (ked ST; st AR,
ST; ktke PR; tolkte AR; qoreti AR) and the v1 PR/AR/ST coverage was not
filed. The corrected probe is segmentation-aware, and its rule is
stated here in full so the Stage A record can carry it verbatim:

  Population: the development partition of the corpus of record
  (inscriptions.jsonl rows with in_corpus_v6 true, minus the 33
  held-out texts), tokenized on whitespace and periods, folded
  (NFD, combining marks stripped, ḫ/ḥ to h, ṭ/ṯ to t, š to s,
  hyphens dropped) — as v1.
  Segmentation: a token is attributed by longest-prefix match
  against the folded forms and registered variants of EVERY entry
  of the gold lexicon of record (the program's form inventory),
  not only the 40 anchors. A token attests anchor A iff the
  longest lexicon form prefixing it is a form or variant of A;
  the remainder after the prefix (suffix material written solid,
  or a hyphen-led continuation) is recorded with the match. A
  token whose longest prefixing lexicon form belongs to a
  non-anchor entry attests no anchor: it is another lexeme. A
  token with no lexicon prefix attests nothing. Every match is
  filed with its token and remainder, so each presence call is
  auditable token by token.
  Presence: for PR/AR/ST, an anchor is present in a channel iff
  the corrected probe attests it in at least one development
  text, except the cells the freeze itself rules not separable
  (mkdi ST, l- ST), which stay absent on their registered cause:
  no probe can cure a non-separability caution. A folded form
  shorter than two letters (l-) is not probe-decidable and is
  decided by the registered cause alone.

The 2026-12-04 baseline is filed as measured under an unreproducible
probe: its counts cannot be re-derived from the pinned
inscriptions.jsonl by its stated method (this script re-derives the
worked example mechanically: the audit files abr at 7 tokens / 5
texts; exact-token matching over all rows of the pinned file yields
3 tokens / 1 text). The baseline therefore enters the delta as a
baseline of record with that finding attached, and no Stage A
presence determination rests on it. CL and CT adjudication, both
exhibits, the eligible-set freeze mechanics, and the 434-text
adjudication are unchanged from v1; only the PR/AR/ST presence
determinations and their deltas change.

On start, any pre-existing first-pass outputs in OUTDIR are copied
to *-firstpass-2026-12-07 names before the canonical outputs are
written, so the disclosed v1 pass stays on the record.

Machinery of record reused verbatim where the registration reuses it:
- skeleton()/grade() from the Spec 118 execution harness
  (spec118-generator-v1: freeze v2 s4 / Spec 102 s3.2 graded-T ranking).
- norm()/variants_of()/attest() lemma indexing from the RT-M4 pools
  build (build_pools.py, comparanda-pools-2026-12-06).
"""
import collections, csv, functools, hashlib, json, os, re, sys, unicodedata

GLOSSA = "/home/tpierson/.syncyard/worktrees/glossa"
CUST = f"{GLOSSA}/glossa-custody"
SPEC097 = f"{CUST}/spec097/meroitic-kovetsky-src/data"
POOLS = f"{CUST}/comparanda-pools-2026-12-06"
JOIN = f"{GLOSSA}/corpus-join-2026-12-04/work"
FULLJOIN = f"{JOIN}/fulljoin"
TLA = {
    "tla-late-egyptian-v19": f"{CUST}/context-sweep-2026-12/egyptian/sources/tla-late-egyptian-v19/train.jsonl",
    "tla-demotic-v18": f"{CUST}/context-sweep-2026-12/egyptian/sources/tla-demotic-v18/train.jsonl",
}
REPO = f"{GLOSSA}/spec123-stage-a-2026-12-07"
AUDIT121 = f"{REPO}/specs/121-meroitic-gloss-induction-successor/records/stage-a-expressibility-audit-2026-12-04.md"
OUTDIR = sys.argv[1] if len(sys.argv) > 1 else f"{REPO}/specs/123-meroitic-gloss-induction-benchmark/records"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()

def log(m):
    print(m, flush=True)

# ---------------------------------------------------------------- KC-2 pins
PINS = {
    f"{SPEC097}/gold_lexicon.json": "1215f194be37d3c03c22638a0710e55f4e5d80bc306b6fbd61b42ea7cc0c4055",
    f"{SPEC097}/inscriptions.jsonl": "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4",
    f"{POOLS}/contact-pool.json": "958c8c5d6cad64e9a76ed8c064eda7cb08149d973dd50e86148940a341cd13a6",
    f"{POOLS}/comparative-pool.json": "bb88c9ec0f028d9d0933207079784ed3bdd67ce5da39e180a6f900a8ac0be0fe",
    f"{POOLS}/coverage.json": "06411aa0dfe3700af66a2a1eb25fbb465902b0399e42e7c70fb83b0584084581",
    f"{POOLS}/SOURCES.md": "64bc753aac1bafdabf5abf23fda801669817652570f50ba58e07b3007f39e72a",
}
join_pins = json.load(open(f"{FULLJOIN}/artifact-pins.json"))
texts_pin = None
for k, v in (join_pins.items() if isinstance(join_pins, dict) else []):
    if "texts-full" in str(k):
        texts_pin = v if isinstance(v, str) else v.get("sha256")
if texts_pin:
    PINS[f"{FULLJOIN}/texts-full.csv"] = texts_pin
pin_results = {}
for path, want in PINS.items():
    got = sha256(path)
    pin_results[os.path.basename(path)] = {"want": want, "got": got, "match": got == want}
    if got != want:
        log(f"KC-2 PIN MISMATCH: {path}\n  want {want}\n  got  {got}")
        sys.exit(2)
log(f"[pins] all {len(PINS)} objects match their pins (texts-full.csv pin from join artifact-pins.json: {texts_pin})")

# ------------------------------------------------- machinery (Spec 118, verbatim)
ASJP_MAP = {"ɡ": "g", "ɣ": "g", "ʋ": "v", "ɟ": "j", "ʄ": "j", "χ": "h",
            "ħ": "h", "x": "h", "q": "k", "3": "e", "5": "n", "7": "", "8": "t"}
DIA_FOLD = {"ḥ": "h", "ḫ": "h", "ṭ": "t", "ṯ": "t", "š": "s"}

@functools.lru_cache(maxsize=None)
def skeleton(form, asjp=False):
    f = unicodedata.normalize("NFD", (form or "").lower())
    f = "".join(c for c in f if not unicodedata.combining(c))
    if asjp:
        f = "".join(ASJP_MAP.get(c, c) for c in f)
    f = "".join(DIA_FOLD.get(c, c) for c in f)
    f = re.sub(r"[^a-z]", "", f)
    return re.sub(r"[aeiou]", "", f)

@functools.lru_cache(maxsize=None)
def grade(mer_form, comp_form):
    a, b = skeleton(mer_form), skeleton(comp_form, asjp=True)
    if not a or not b:
        return 0
    if a[0] != b[0]:
        return 0
    if len(a) == 1 or len(b) == 1 or a[1] == b[1]:
        return 2
    return 1

def lensim(a_form, b_form):
    a, b = skeleton(a_form), skeleton(b_form, asjp=True)
    if not a or not b:
        return 0.0
    return 1.0 - abs(len(a) - len(b)) / max(len(a), len(b))

# ------------------------------------------- machinery (RT-M4 pools build, verbatim norm/variants)
def norm(s):
    if s is None:
        return ""
    s = unicodedata.normalize("NFC", s).lower()
    rep = {"Ꜣ": "3", "ꜣ": "3", "ꜥ": "a", "ḥ": "h", "ḫ": "h", "ṯ": "t",
           "ḏ": "d", "š": "s", "ꞽ": "j", "Ꞽ": "j", "ỉ": "j"}
    for k, v in rep.items():
        s = s.replace(k, v)
    s = re.sub(r"[\s\-\.\(\)=_,]", "", s)
    return s

def variants_of(n):
    out = {n}
    if n.endswith("j"):
        out.add(n[:-1] + "y")
    if n.endswith("y"):
        out.add(n[:-1] + "j")
    if n.endswith("t"):
        out.add(n[:-1])
    for v in list(out):
        out.add(v.replace("j", "i"))
        out.add(v.replace("i", "j"))
    return out

# ---------------------------------------------------------------- load objects
lexicon = json.load(open(f"{SPEC097}/gold_lexicon.json", encoding="utf-8"))
entries = lexicon["entries"] if isinstance(lexicon, dict) else lexicon
by_form = {e["form"]: e for e in entries}

def freeze_rule(e):
    if e.get("confidence") != "certain":
        return False
    for s in e.get("sources", []):
        a, y = s.get("author", ""), s.get("year")
        if "Rilly" in a and y == 2016:
            return True
        if "de Voogt" in a and y == 2012:
            return True
    return False

ANCHORS = sorted([e["form"] for e in entries if freeze_rule(e)])
SPEC40 = ["abr", "kdi", "ato", "ked", "l-", "mlo", "st", "qo", "wos", "sorey",
          "amni", "amnpte", "apedemk", "qore", "ktke", "pqr", "ant", "apote",
          "pelmos", "ssor", "bedewe", "tolkte", "qoreti", "kdite", "ste",
          "wide", "sem", "mte", "yetmde", "at", "asr", "nbr", "mk", "mkdi",
          "tedḫe", "terike", "tewiseti", "lẖ", "mẖe", "kisri"]
assert sorted(ANCHORS) == sorted(SPEC40), f"freeze rule mismatch: {sorted(set(ANCHORS) ^ set(SPEC40))}"
ANCHORS = SPEC40  # spec.md s2 enumeration order
log(f"[freeze] freeze rule over the pinned lexicon reproduces exactly the 40 anchors")

contact = json.load(open(f"{POOLS}/contact-pool.json", encoding="utf-8"))["entries"]
compar = json.load(open(f"{POOLS}/comparative-pool.json", encoding="utf-8"))["entries"]
coverage = json.load(open(f"{POOLS}/coverage.json", encoding="utf-8"))
MARKS = {a: coverage["per_anchor"][a]["expressibility_marks"] for a in ANCHORS}
mark_counts = collections.Counter(c for a in ANCHORS for c in MARKS[a])
assert mark_counts == {"CL": 10, "CT": 21, "PR": 17, "AR": 13, "ST": 26}, dict(mark_counts)
log(f"[marks] in-principle marks per anchor reproduced: {dict(mark_counts)} = 87")

# ------------------------------------------------- baseline: Spec 121 audit, parsed from its filed table
base121 = {}
for line in open(AUDIT121, encoding="utf-8"):
    m = re.match(r"\| \d+ \| ([^|]+) \| [^|]* \| (P|–) \| (P|–) \| (P|–) \| (P|–) \| (P|–) \|", line)
    if m:
        form = m.group(1).strip()
        base121[form] = {c: (m.group(i + 2) == "P") for i, c in enumerate(["CL", "CT", "PR", "AR", "ST"])}
assert len(base121) == 40, len(base121)
b121_counts = collections.Counter(c for a in base121 for c in base121[a] if base121[a][c])
# The 2026-12-04 audit's filed summary reads CT 14, but its own per-anchor
# table parses to CT 15: its s3 delta text counts pqr among the CT-absent
# in-principle marks, and pqr carries no CT mark in the freeze map (21 CT
# marks, 6 absent in the table, 15 present). The baseline of record for
# this execution is the audit's per-anchor table (the auditable artifact);
# the summary discrepancy is disclosed on the face of the Stage A record,
# and Spec 121's record is not edited (non-interference, spec.md s9).
assert b121_counts == {"CL": 8, "CT": 15, "PR": 14, "AR": 13, "ST": 21}, dict(b121_counts)
BASELINE_DISCREPANCY = ("Spec 121 audit summary files CT coverage as 14; its per-anchor table parses to 15 "
                        "(the s3 delta text counts pqr as a CT-absent in-principle mark, but pqr carries no "
                        "CT mark in the freeze map). Baseline used here: the per-anchor table.")
log(f"[baseline] Spec 121 audit table parsed: 40 anchors; counts {dict(b121_counts)} (filed summary: CL 8, CT 14, PR 14, AR 13, ST 21; CT summary/table discrepancy disclosed)")

# Cells the freeze itself rules not separable in the corpus (registered
# cause, freeze caution): these stay absent on that cause under any
# probe. The 2026-12-04 audit's probe-zero/transcription-artefact (PZ)
# classifications are NOT carried into v2: the corrected probe decides
# those cells directly, and the 2026-12-04 figures enter only as the
# delta baseline, filed as measured under an unreproducible probe.
NS_CELLS = {("mkdi", "ST"), ("l-", "ST")}
BASELINE_PROBE_FINDING = ("the 2026-12-04 audit's probe counts are not reproducible from the pinned "
                          "inscriptions.jsonl by its stated method (worked example re-derived by this "
                          "script: the audit files abr at 7 tokens / 5 texts; exact-token matching over "
                          "all rows of the pinned file yields 3 tokens / 1 text). The 2026-12-04 baseline "
                          "is therefore filed as measured under an unreproducible probe; it is the delta "
                          "baseline of record, and no v2 presence determination rests on it.")

# ------------------------------------------------- development-corpus attestation probe (PR/AR/ST supply)
held33 = {r["rem_id"] for r in json.load(open(f"{JOIN}/heldout-33.json"))}
insc = [json.loads(l) for l in open(f"{SPEC097}/inscriptions.jsonl", encoding="utf-8")]
dev_texts = {}
for r in insc:
    if r.get("in_corpus_v6") and r["id"] not in held33:
        t = r.get("open_text") or r.get("text") or ""
        if t.strip():
            dev_texts[r["id"]] = t
log(f"[probe] development partition of the joined corpus of record: {len(dev_texts)} texts with text (368 corpus texts minus the 33 held-out)")

FOLD = {"ḫ": "h", "ḥ": "h", "ṭ": "t", "ṯ": "t", "š": "s", "-": ""}
def fold_tok(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return "".join(FOLD.get(c, c) for c in t)

dev_tokens = {tid: re.split(r"[\s.]+", t) for tid, t in dev_texts.items()}

# --- baseline reproducibility check (the unreproducible-probe finding,
# re-derived mechanically, not asserted): exact-token count of abr over
# ALL rows of the pinned inscriptions.jsonl, the 2026-12-04 audit's
# stated method and population.
abr_all_tok = abr_all_txt = 0
for r in insc:
    t = r.get("open_text") or r.get("text") or ""
    hits = sum(1 for tok in re.split(r"[\s.]+", t) if tok == "abr" or tok.startswith("abr-"))
    abr_all_tok += hits
    if hits:
        abr_all_txt += 1
BASELINE_REPRO = {"anchor": "abr", "filed_2026_12_04": {"tokens": 7, "texts": 5},
                  "rederived_exact_token_all_rows": {"tokens": abr_all_tok, "texts": abr_all_txt},
                  "rows_in_pinned_file": len(insc)}
log(f"[baseline-repro] abr exact-token over all {len(insc)} rows: {abr_all_tok} tokens / {abr_all_txt} texts "
    f"(2026-12-04 audit files 7 / 5) — baseline filed as measured under an unreproducible probe")

# --- corrected segmentation-aware probe (rule stated in the docstring).
# Longest-prefix attribution against the folded forms and variants of
# every entry of the gold lexicon of record.
LEX_PREFIX = {}  # folded form -> set of entry forms it belongs to
for e in entries:
    for f in [e["form"]] + list(e.get("variants") or []):
        ff = fold_tok(f)
        if ff:
            LEX_PREFIX.setdefault(ff, set()).add(e["form"])
PREFIX_FORMS = sorted(LEX_PREFIX, key=len, reverse=True)

def attribute_token(ftok):
    """Return (winning folded prefix, remainder) by longest-prefix match
    over the whole lexicon, or (None, None)."""
    for pf in PREFIX_FORMS:
        if ftok.startswith(pf):
            return pf, ftok[len(pf):]
    return None, None

def probe_v2(anchor):
    """Corrected probe for one anchor: v1 strict counts (whole-token /
    hyphen-prefix over the anchor's own forms, kept for comparison) plus
    the segmentation-aware attestation and its match evidence."""
    forms = [anchor] + list(by_form[anchor].get("variants") or [])
    folded_forms = {fold_tok(f) for f in forms}
    decidable = min(len(fold_tok(f)) for f in forms) >= 2
    strict_tok = strict_txt = 0
    seg_tok = 0
    seg_txt = set()
    matches = []
    for tid, toks in dev_tokens.items():
        st_here = False
        for tok in toks:
            if not tok:
                continue
            if any(tok == f or tok.startswith(f + "-") for f in forms):
                strict_tok += 1
                st_here = True
            if not decidable:
                continue
            ftok = fold_tok(tok)
            if not ftok:
                continue
            pf, rem = attribute_token(ftok)
            if pf is not None and pf in folded_forms:
                seg_tok += 1
                seg_txt.add(tid)
                if len(matches) < 25:
                    matches.append({"text": tid, "token": tok, "prefix": pf, "remainder": rem})
        if st_here:
            strict_txt += 1
    return {"decidable": decidable,
            "strict_tokens": strict_tok, "strict_texts": strict_txt,
            "seg_tokens": seg_tok, "seg_texts": len(seg_txt),
            "attested_texts": len(seg_txt),
            "matches_sample": matches}

PROBES = {a: probe_v2(a) for a in ANCHORS}
for a in ANCHORS:
    p = PROBES[a]
    log(f"[probe] {a}: strict {p['strict_tokens']} tok / {p['strict_texts']} txt; "
        f"segmentation-aware {p['seg_tokens']} tok / {p['seg_texts']} txt (decidable={p['decidable']})")

# ------------------------------------------------- TLA lemma inventories (CT supply + exhibit)
lemma_index = collections.defaultdict(list)
lemma_forms = {}  # (corpus, lemma_id) -> raw form
for corpus, path in TLA.items():
    per_lemma = {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            seen = set()
            for tok in rec.get("lemmatization", "").split():
                if "|" not in tok:
                    continue
                lid, form = tok.split("|", 1)
                key = (lid, form)
                c = per_lemma.setdefault(key, [0, 0])
                c[0] += 1
                if key not in seen:
                    c[1] += 1
                    seen.add(key)
    for (lid, form), (tok_n, sent_n) in per_lemma.items():
        lemma_index[norm(form)].append({"corpus": corpus, "lemma_id": lid, "lemma_form": form,
                                         "token_count": tok_n, "sentence_count": sent_n})
        lemma_forms[(corpus, lid)] = form
log(f"[tla] lemma inventories built: {sum(len(v) for v in lemma_index.values())} lemma records over {len(TLA)} corpora")

# ---------------------------------------------------------------- adjudication
ADJ = {}
for a in ANCHORS:
    row = {"form": a, "gloss": by_form[a]["gloss"], "channels": {}}
    # ---- CL
    if "CL" in MARKS[a]:
        mine = [e for e in compar if e["anchor"] == a]
        supply = [e for e in mine if not e["quarantine"] and not e.get("concept_adjacent")]
        quar = [e for e in mine if e["quarantine"]]
        concepts = {e["concept"] for e in supply} or {e["concept"] for e in mine}
        row["channels"]["CL"] = {
            "present": len(supply) > 0,
            "basis": ("non-quarantined ASJP rows carry the true concept in the comparative pool"
                      if supply else
                      "covered only by quarantined proto-form entries; excluded from supply under rules Q/D"),
            "true_concept_forms_in_supply": len(supply),
            "gross_entries": len(mine), "quarantined_entries": len(quar),
            "dl_flag_sources": ["gold lexicon of record"] + (["proto-form source (comparative pool)"] if quar else []),
        }
    # ---- CT
    if "CT" in MARKS[a]:
        mine = [e for e in contact if e["anchor"] == a]
        stated = [e for e in mine if e.get("donor_form")]
        attested = [e for e in stated if e.get("tla_attestation")]
        langs = sorted({e["donor_language"] for e in stated})
        if attested:
            cause = "stated donor form attested in the TLA lemma inventories in custody (lawful supply side)"
            present = True
        elif stated and langs and all(l in ("Greek", "Latin") for l in langs):
            cause = "stated equation is Greek/Latin only; no Greek corpus is in custody"
            present = False
        elif stated:
            cause = ("stated Egyptian/Demotic donor form not attested in the TLA Late Egyptian v19 / "
                     "Demotic v18 lemma inventories in custody; the Earlier Egyptian v18 export is "
                     "absent from custody (gap G-2)")
            present = False
        else:
            cause = "no stated donor form in any custody source (pools record gap G-3)"
            present = False
        row["channels"]["CT"] = {
            "present": present, "basis": cause,
            "stated_equations": len(stated), "donor_languages": langs,
            "tla_attested_equations": len(attested),
            "tla_attestation_hits": sum(len(e["tla_attestation"]) for e in attested),
            "dl_flag_sources": ["gold lexicon of record"] + (["contact-pool pairing source"] if stated else []),
        }
    # ---- PR / AR / ST (v2: presence decided by the corrected
    # segmentation-aware probe alone; the 2026-12-04 audit enters only
    # as the delta baseline, filed as measured under an unreproducible
    # probe; the freeze's non-separability cells stay absent on their
    # registered cause)
    for ch in ("PR", "AR", "ST"):
        if ch not in MARKS[a]:
            continue
        p = PROBES[a]
        was = base121[a][ch]
        if (a, ch) in NS_CELLS:
            present = False
            basis = ("absent on a registered non-separability cause (freeze caution): the form is not "
                     "separable in the corpus, which no probe can cure; the cell is not probe-decidable")
            delta_reason = "unchanged absence; registered cause, not a measurement"
        elif not p["decidable"]:
            present = False
            basis = "folded form shorter than two letters; not probe-decidable; no lawful attestation basis in the supply of record"
            delta_reason = "absence carried; the form is not probe-decidable"
        elif p["attested_texts"] > 0:
            present = True
            basis = ("attested in the development partition of the corpus of record under the corrected "
                     "segmentation-aware probe (longest-prefix attribution over the gold lexicon's form "
                     "inventory); matches filed with tokens and remainders")
            delta_reason = ("gain against the 2026-12-04 baseline: the form is attested inside joined/suffixed "
                            "tokens the baseline probe (and the v1 probe) could not see"
                            if not was else
                            "confirmed against the 2026-12-04 baseline by the corrected probe")
        else:
            present = False
            basis = ("no attestation in the development partition under the corrected segmentation-aware "
                     "probe (held-out texts are not supply)")
            delta_reason = ("loss against the 2026-12-04 baseline: the baseline counted the form present, "
                            "but the corrected probe over the pinned corpus finds no attestation in the "
                            "development partition; the baseline was measured under an unreproducible probe"
                            if was else
                            "unchanged absence under the corrected probe")
        row["channels"][ch] = {"present": present, "basis": basis, "delta_reason": delta_reason,
                               "baseline_2026_12_04_present": was,
                               "probe_decidable": p["decidable"],
                               "probe_strict_tokens": p["strict_tokens"], "probe_strict_texts": p["strict_texts"],
                               "probe_seg_tokens": p["seg_tokens"], "probe_seg_texts": p["seg_texts"],
                               "probe_attested_texts": p["attested_texts"],
                               "probe_matches_sample": p["matches_sample"],
                               "dl_flag_sources": ["gold lexicon of record"]}
    ADJ[a] = row

COUNTS = {}
for ch in ["CL", "CT", "PR", "AR", "ST"]:
    mine = [a for a in ANCHORS if ch in MARKS[a]]
    now = [a for a in mine if ADJ[a]["channels"][ch]["present"]]
    COUNTS[ch] = {"in_principle": len(mine), "baseline_2026_12_04": sum(1 for a in mine if base121[a][ch]),
                  "present": len(now), "present_anchors": now,
                  "absent_anchors": [a for a in mine if a not in now]}
    log(f"[coverage] {ch}: {len(now)} of {len(mine)} present (baseline {COUNTS[ch]['baseline_2026_12_04']})")

# CL ambiguity: rival concept count over the non-quarantined supply
cl_supply = [e for e in compar if not e["quarantine"]]
CL_RIVAL_CONCEPTS = sorted({e["concept"] for e in cl_supply})
log(f"[ambiguity] CL rival concepts in supply: {len(CL_RIVAL_CONCEPTS)}")

# ---------------------------------------------------------------- exhibits (spec.md s6)
# ---- CL exhibit: Spec 118 graded-T ranking over the CL supply; proto leg over the 5 proto entries.
cl_by_concept = collections.defaultdict(list)
for e in cl_supply:
    cl_by_concept[e["concept"]].append(e["form"])
def cl_rank(anchor_form, prior_anchors):
    scored = []
    for c, forms in cl_by_concept.items():
        best = max(grade(anchor_form, f) for f in forms)
        prior = sum(max(grade(o, f) for f in forms) for o in prior_anchors)
        ls = max(lensim(anchor_form, f) for f in forms if grade(anchor_form, f) == best) if best else 0.0
        scored.append((-best, -prior, -ls, c))
    scored.sort()
    return [s[3] for s in scored]

proto_entries = [e for e in compar if e["quarantine"]]
cl_exhibit_items = []
cl10 = [a for a in ANCHORS if "CL" in MARKS[a]]
for a in cl10:
    mine = [e for e in compar if e["anchor"] == a]
    true_concepts = {e["concept"] for e in mine if not e.get("concept_adjacent")}
    if any(not e["quarantine"] for e in mine):
        others = [o for o in cl10 if o != a]
        ranking = cl_rank(a, others)
        top = ranking[0]
        rec = top in true_concepts
        cl_exhibit_items.append({"anchor": a, "leg": "ASJP concept ranking", "true_concept": sorted(true_concepts),
                                 "top_ranked": top, "recovered": rec})
    else:
        scored = sorted((-grade(a, e["form"]), -lensim(a, e["form"]), e["form"], e["anchor"]) for e in proto_entries)
        top_anchor = scored[0][3]
        cl_exhibit_items.append({"anchor": a, "leg": "proto-form ranking", "true_concept": sorted(true_concepts),
                                 "top_ranked": f"proto form of {top_anchor}", "recovered": top_anchor == a})
cl_rec = sum(1 for i in cl_exhibit_items if i["recovered"])
CL_EXHIBIT = {"items": cl_exhibit_items, "n": len(cl_exhibit_items), "recovered": cl_rec,
              "rate": cl_rec / len(cl_exhibit_items)}
log(f"[exhibit] CL: {cl_rec} of {len(cl_exhibit_items)} known correspondences recovered (rate {CL_EXHIBIT['rate']:.3f})")

# ---- CT exhibit: graded-T ranking over the TLA lemma inventory; apedemk/qore uncovered-by-form.
lemma_candidates = sorted({lf for lf in lemma_forms.values()})
def ct_rank(mer_form):
    scored = sorted((-grade(mer_form, lf), -lensim(mer_form, lf), lf) for lf in lemma_candidates)
    return scored
ct_stated = {}
for e in contact:
    if e.get("donor_form"):
        ct_stated.setdefault(e["anchor"], []).append(e)
ct_exhibit_items = []
for a in sorted(ct_stated):
    ranked = ct_rank(a)
    top_form = ranked[0][2]
    top_skel = skeleton(top_form)
    hit = any(skeleton(e["donor_form"]) == top_skel for e in ct_stated[a])
    ct_exhibit_items.append({"anchor": a, "donor_forms": sorted({e["donor_form"] for e in ct_stated[a]}),
                             "top_ranked_lemma": top_form, "recovered": hit})
ct_rec = sum(1 for i in ct_exhibit_items if i["recovered"])
CT_EXHIBIT = {"items": ct_exhibit_items, "n": len(ct_exhibit_items), "recovered": ct_rec,
              "rate": ct_rec / len(ct_exhibit_items) if ct_exhibit_items else 0.0,
              "uncovered_by_form": ["apedemk", "qore"]}
log(f"[exhibit] CT: {ct_rec} of {len(ct_exhibit_items)} stated equations recovered (rate {CT_EXHIBIT['rate']:.3f}); apedemk/qore CT-uncovered-by-form")

EXHIBITS = {
    "CL": {**CL_EXHIBIT, "th1_admissible": CL_EXHIBIT["n"] >= 5 and CL_EXHIBIT["rate"] >= 0.50},
    "CT": {**CT_EXHIBIT, "th1_admissible": CT_EXHIBIT["n"] >= 5 and CT_EXHIBIT["rate"] >= 0.50},
    "PR": {"constituted": False, "th1_admissible": False,
           "reason": "the channel's frozen supply is attestation context material and carries no candidate-gloss supply; no deterministic recovery procedure over context material is registered, so no detection-rate exhibit can be constituted under rule L; the channel's evidence enters Stage B only through the Part V arms test"},
    "AR": {"constituted": False, "th1_admissible": False,
           "reason": "the channel's frozen supply is attestation context material and carries no candidate-gloss supply; no deterministic recovery procedure over context material is registered, so no detection-rate exhibit can be constituted under rule L; the channel's evidence enters Stage B only through the Part V arms test"},
    "ST": {"constituted": False, "th1_admissible": False,
           "reason": "the channel's frozen supply is attestation context material and carries no candidate-gloss supply; no deterministic recovery procedure over context material is registered, so no detection-rate exhibit can be constituted under rule L; the channel's evidence enters Stage B only through the Part V arms test"},
}

# ---------------------------------------------------------------- eligible-set freeze
FREEZE = {}
for ch in ["CL", "CT", "PR", "AR", "ST"]:
    elig = COUNTS[ch]["present_anchors"]
    FREEZE[ch] = {"eligible": elig, "n": len(elig), "th2_floor_met": len(elig) >= 5,
                  "exhibit_admissible": EXHIBITS[ch].get("th1_admissible", False),
                  "admissible_to_stage_b": len(elig) >= 5 and EXHIBITS[ch].get("th1_admissible", False)}
arms_population = sorted({a for ch in FREEZE if FREEZE[ch]["admissible_to_stage_b"] for a in FREEZE[ch]["eligible"]})
ARMS_SPLIT = {"population": arms_population,
              "propagation_set": [a for i, a in enumerate(arms_population) if i % 2 == 0],
              "held_out_set": [a for i, a in enumerate(arms_population) if i % 2 == 1],
              "rule": "population sorted alphabetically; even indices (0-based) form the propagation set, odd indices the held-out scoring set; frozen at Stage A before any Stage B run"}
log(f"[freeze] eligible sets: " + ", ".join(f"{ch}={FREEZE[ch]['n']}" for ch in FREEZE) +
    f"; admissible to Stage B: {[ch for ch in FREEZE if FREEZE[ch]['admissible_to_stage_b']]}")

# ---------------------------------------------------------------- 434-text genre/stratum adjudication
texts = list(csv.DictReader(open(f"{FULLJOIN}/texts-full.csv", encoding="utf-8")))
cand = [r for r in texts if r["partition_class"] == "CANDIDATE_NEW_SEALED"]
assert len(cand) == 434, len(cand)
page_lines = collections.defaultdict(list)
for line in open(f"{FULLJOIN}/attestations-full.jsonl", encoding="utf-8"):
    rec = json.loads(line)
    page_lines[(rec["file"], rec["page"])].extend(rec.get("lines", []))
for line in open(f"{FULLJOIN}/textlayer.jsonl", encoding="utf-8"):
    rec = json.loads(line)
    page_lines[(rec["file"], rec["page"])].extend(rec.get("text", "").split("\n"))
shard_dir = f"{FULLJOIN}/ocr_shards"
for fn in os.listdir(shard_dir):
    m = re.match(r"(.+)__p(\d+)\.txt$", fn)
    if m:
        with open(os.path.join(shard_dir, fn), encoding="utf-8", errors="replace") as fh:
            page_lines[(m.group(1), int(m.group(2)))].extend(fh.read().split("\n"))
log(f"[434] page-text index built over {len(page_lines)} witness pages")

GENRE_RULES = [
    ("FUNERARY", ["funerary", "funerär", "grabstele", "grabinschrift", "totenstele", "totentext",
                  "stèle funéraire", "stele funer", "epitaph", "begräbnis", "funéraire"]),
    ("OSTRACON", ["ostrak", "ostrac"]),
    ("GRAFFITO", ["graffit"]),
    ("DIPINTO", ["dipinto", "dipinti"]),
    ("OFFERING_TABLE", ["offering table", "opfertisch", "opferstele", "opfertafel", "table d'offrande"]),
    ("TEMPLE_INSCRIPTION", ["tempelinschrift", "temple inscription", "temple wall", "tempelwand"]),
    ("ROCK_INSCRIPTION", ["felsinschrift", "felseninschrift", "rock inscription"]),
    ("AMULET_OR_SEAL", ["amulett", "amulet", "siegel", "fingerring"]),
    ("STATUE_INSCRIPTION", ["statue", "statuette"]),
    ("STELA", ["stela", "stele", "stèle"]),
]
def adjudicate_434(r):
    witnesses = [w.strip() for w in r["witnesses"].split(";") if w.strip()]
    series = []
    for w in witnesses:
        f = w.split("#")[0]
        if "mnl-issue" in f:
            series.append(("MNL", re.search(r"issue(\d+)", f).group(1)))
        elif "kush" in f:
            mm = re.search(r"vol(\d+)|kush(\d+)", f)
            series.append(("Kush", (mm.group(1) or mm.group(2)) if mm else "?"))
        elif "snr" in f:
            series.append(("SNR", re.search(r"(\d+)", f).group(1)))
        else:
            series.append((f, ""))
    stratum = "; ".join(f"{s} issue/volume {n} notice stratum" if s in ("MNL",) else
                        f"{s} vol. {n} notice stratum" for s, n in series)
    stem = r["stem"]
    mention_lines = []
    for w in witnesses:
        f, _, p = w.partition("#p")
        for ln in page_lines.get((f, int(p)), []):
            if stem in ln or f"REM {stem}" in ln or f"REM{stem}" in ln:
                mention_lines.append(ln)
    genre, basis = None, ""
    low = [ln.lower() for ln in mention_lines]
    for gname, keys in GENRE_RULES:
        for i, ln in enumerate(low):
            for k in keys:
                if k in ln:
                    genre, basis = gname, f"notice line names the type ({k}): {mention_lines[i].strip()[:160]}"
                    break
            if genre:
                break
        if genre:
            break
    if genre:
        status, cause = "ADJUDICATED", ""
    elif mention_lines:
        status, cause = "UNDETERMINED", "notice lines naming the key state no text type"
    else:
        status, cause = "UNDETERMINED", "no notice lines naming the key in the custody page text"
    return {"rem_key": r["rem_key"], "genre": genre or "", "genre_basis": basis,
            "stratum": stratum, "status": status, "undetermined_cause": cause,
            "witnesses": r["witnesses"], "hit_kinds": r["hit_kinds"]}

ADJ434 = [adjudicate_434(r) for r in cand]
n_adj = sum(1 for r in ADJ434 if r["status"] == "ADJUDICATED")
log(f"[434] adjudicated {n_adj} of 434; UNDETERMINED {434 - n_adj} (all with cause)")

# ---------------------------------------------------------------- write outputs
os.makedirs(OUTDIR, exist_ok=True)
# Preserve the disclosed v1 first pass before the canonical outputs are
# overwritten: the first-pass files stay on the record under
# *-firstpass-2026-12-07 names.
import shutil
for _name in ("stage-a-results-2026-12-07.json", "stage-a-434-adjudication-2026-12-07.csv"):
    _src = os.path.join(OUTDIR, _name)
    _dst = os.path.join(OUTDIR, _name.replace("2026-12-07", "firstpass-2026-12-07"))
    if os.path.exists(_src) and not os.path.exists(_dst):
        shutil.copyfile(_src, _dst)
        log(f"[out] first-pass output preserved as {_dst}")
results = {
    "spec": "123", "stage": "A", "execution": "stage-a-execution-v2-2026-12-07.py",
    "supersedes_first_pass": "stage-a-execution-2026-12-07.py (v1; its PR/AR/ST coverage was not filed: whole-token probe defect, disclosed on the face of the Stage A record)",
    "probe_rule": ("segmentation-aware attestation over the development partition: tokens folded and "
                   "attributed by longest-prefix match against the folded forms and registered variants "
                   "of every entry of the gold lexicon of record; a token attests an anchor iff the "
                   "longest prefixing lexicon form is that anchor's form or variant; the remainder is "
                   "recorded with each match; presence for PR/AR/ST is attestation in at least one "
                   "development text, except the freeze's non-separability cells (mkdi ST, l- ST), "
                   "which stay absent on their registered cause; folded forms shorter than two letters "
                   "are not probe-decidable"),
    "baseline_probe_finding": BASELINE_PROBE_FINDING,
    "baseline_repro_check": BASELINE_REPRO,
    "pins": pin_results,
    "extra_input_hashes": {
        "attestations-full.jsonl": sha256(f"{FULLJOIN}/attestations-full.jsonl"),
        "heldout-33.json": sha256(f"{JOIN}/heldout-33.json"),
        "tla-late-egyptian-v19/train.jsonl": sha256(TLA["tla-late-egyptian-v19"]),
        "tla-demotic-v18/train.jsonl": sha256(TLA["tla-demotic-v18"]),
    },
    "baseline_discrepancy": BASELINE_DISCREPANCY,
    "coverage": COUNTS,
    "cl_rival_concepts": CL_RIVAL_CONCEPTS,
    "adjudication": [ADJ[a] for a in ANCHORS],
    "exhibits": EXHIBITS,
    "freeze": FREEZE,
    "arms_split": ARMS_SPLIT,
    "adjudication_434_summary": {"total": 434, "adjudicated": n_adj, "undetermined": 434 - n_adj,
                                 "genre_counts": dict(collections.Counter(r["genre"] for r in ADJ434 if r["genre"]))},
}
with open(f"{OUTDIR}/stage-a-results-2026-12-07.json", "w", encoding="utf-8") as fh:
    json.dump(results, fh, ensure_ascii=False, indent=1, sort_keys=True)
with open(f"{OUTDIR}/stage-a-434-adjudication-2026-12-07.csv", "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["rem_key", "genre", "genre_basis", "stratum", "status", "undetermined_cause", "witnesses", "hit_kinds"])
    w.writeheader()
    for r in ADJ434:
        w.writerow(r)
log(f"[out] stage-a-results-2026-12-07.json and stage-a-434-adjudication-2026-12-07.csv written to {OUTDIR}")
print(json.dumps({"coverage": {c: COUNTS[c]["present"] for c in COUNTS},
                  "exhibits": {c: (EXHIBITS[c].get("rate"), EXHIBITS[c].get("th1_admissible")) for c in EXHIBITS},
                  "freeze": {c: FREEZE[c]["n"] for c in FREEZE},
                  "admissible": [c for c in FREEZE if FREEZE[c]["admissible_to_stage_b"]],
                  "arms_population": arms_population,
                  "adj434": n_adj}, ensure_ascii=False))
