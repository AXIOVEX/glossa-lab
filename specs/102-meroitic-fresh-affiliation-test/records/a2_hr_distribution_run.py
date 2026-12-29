"""A-2 deciding test — corpus distribution of the folded hr tokens.

Implements the registered method of
specs/102-meroitic-fresh-affiliation-test/records/a2-hr-distribution-study-2026-12-28.md
exactly: Spec 120 sec.3 basis (inscriptions.jsonl, exact-text dedup,
pipeline-v2 tokenisation, norm_form matching), the sec.4 cue sets, and
the sec.5 outcome rule. Read-only on the corpus. Phase C2, 2026-12-28.
"""
import json, re, hashlib, unicodedata, sys

CORPUS = "/home/tpierson/.chronomesh/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/data/inscriptions.jsonl"
EXPECTED_SHA = "1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4"

def norm_form(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("h", "x")

def tokens_of(text):
    return [t for t in re.split(r"[\s.]+", text.lower()) if t]

def is_numeral(tok):
    return tok.isdigit()

raw = open(CORPUS, "rb").read()
sha = hashlib.sha256(raw).hexdigest()
assert sha == EXPECTED_SHA, f"corpus pin mismatch: {sha}"
rows = [json.loads(l) for l in raw.decode("utf-8").splitlines() if l.strip()]
seen = {}
for r in rows:
    if r.get("text"):
        seen.setdefault(r["text"], r)
texts = list(seen.values())
assert len(texts) == 368, f"basis size {len(texts)} != 368"

def partition(text):
    return "held" if int(hashlib.sha256(text.encode()).hexdigest(), 16) % 10 == 0 else "dev"

POPULATION = {"xr", "xre", "xrw"}                       # sec.3 union of both entries' norm forms
FOOD_FORMS = {"at", "ato", "ate", "asr"}                # sec.4 FOOD-B certain food set counting forms
DIR_FORMS = {"teneke", "yirewke", "yereqe", "yireqe"}   # sec.4 DIR directional counting forms

occurrences = []
for r in texts:
    toks = tokens_of(r["text"])
    tokset = set(toks)
    for i, t in enumerate(toks):
        if t not in POPULATION:
            continue
        cues = []
        if i > 0 and is_numeral(toks[i - 1]):
            cues.append("FOOD-A")
        if "funerary" in (r.get("kind") or "") and tokset & FOOD_FORMS:
            cues.append("FOOD-B")
        if (tokset & DIR_FORMS) or t == "xrw" or r["id"] == "REM 1061":
            cues.append("DIR")
        food = any(c.startswith("FOOD") for c in cues)
        direc = "DIR" in cues
        cls = "BOTH" if (food and direc) else "FOOD" if food else "DIRECTIONAL" if direc else "NEITHER"
        occurrences.append({
            "token": t, "text_id": r["id"], "site": r.get("site"), "kind": r.get("kind"),
            "partition": partition(r["text"]), "position": i, "n_tokens": len(toks),
            "prev_token": toks[i - 1] if i > 0 else None,
            "cues": cues, "class": cls,
        })

from collections import Counter
by_token = Counter(o["token"] for o in occurrences)
by_class = Counter(o["class"] for o in occurrences)
n_dir = by_class.get("DIRECTIONAL", 0)
n_food = by_class.get("FOOD", 0)
outcome = (
    "FALSIFIER CONDITION MET: zero DIRECTIONAL occurrences and every occurrence "
    "FOOD-classified; the claim is falsified as a distributional claim over the "
    "program corpus, reported for adjudication."
    if n_dir == 0 and n_food == len(occurrences) and len(occurrences) > 0
    else "FALSIFIER CONDITION NOT MET on the registered rule; see occurrence table."
)
result = {
    "study": "A-2 hr distribution (Phase C2, 2026-12-28)",
    "corpus_sha256": sha,
    "basis_texts": len(texts),
    "population": sorted(POPULATION),
    "occurrences_total": len(occurrences),
    "by_token": dict(by_token),
    "by_class": dict(by_class),
    "occurrences": occurrences,
    "outcome_rule_result": outcome,
}
print(json.dumps(result, ensure_ascii=False, indent=1))
