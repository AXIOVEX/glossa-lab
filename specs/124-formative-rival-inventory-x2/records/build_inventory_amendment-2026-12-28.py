#!/usr/bin/env python3
"""Spec 124 inventory builder — GAP-CLOSURE AMENDMENT variant (T010, 2026-12-28).
Derived from build_inventory.py (the registration builder, unchanged) with exactly these changes:
(a) the custody path points at the ChronoMesh custody tree (the Syncyard tree named in the
registration builder was retired 2026-12-22; content is addressed by the SHA-256 pins);
(b) the classification tables move the three entries certified at certain confidence by the
gold-file amendment of 2026-12-28 (gap G-124-1 closer 1) from the tier-2 tables to the counted
formative tables: -ḫ(e) and -kete (gold morphology), kelw (gold lexicon, via FORM_LEX);
(c) the gap block restates G-124-1 as closed and an amendment block carrying the new gold pins
is added to the output. Counting code, the basis, and the exclusion registers are untouched.
The amendment of record is gap-closure-amendment-2026-12-28.md.

Original header: Spec 124 inventory builder. Counting basis (registered, spec.md sec.3):
distinct texts from inscriptions.jsonl only (example phrases excluded);
tokens_of tokenisation (lowercase, split [\\s.]+); a token matches a
control iff it equals norm_form of the headword, of any filed variant,
or of the filed corpus_form (norm_form operative definition, spec.md
sec.3: NFD diacritic fold + h->x + strip of a leading/trailing hyphen
on the form side). Partition: SHA-256(text) mod 10 == 0 -> held
(freeze v2). Classification tables below are the two-pass review of
record (control-inventory-2026-12-07.md, disagreements D-124-1..11);
the eligibility and independence clauses E-1..E-7 are spec.md sec.2."""
import json, hashlib, re, collections, sys, unicodedata
KOV="/home/tpierson/.chronomesh/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/data"
def norm_form(f):
    f=unicodedata.normalize("NFD",f.lower()); f="".join(c for c in f if unicodedata.category(c)!="Mn")
    return f.replace("h","x").strip("-")
def tokens_of(text): return [t for t in re.split(r"[\s.]+", text.lower()) if t and not t.startswith("#")]
STRATA={"funerary":"funerary","royal or temple (stela, wall, cartouche, label)":"royal_temple","document (ostracon, papyrus, wood, vessel)":"document","graffito":"graffito"}
seen={}
for line in open(f"{KOV}/inscriptions.jsonl",encoding="utf-8"):
    d=json.loads(line); t=(d.get("text") or "").strip()
    if t and t not in seen: seen[t]=d
dev=[]; held=[]
for t,d in seen.items():
    s=STRATA.get(d.get("kind","?"),"other")
    h=int(hashlib.sha256(t.encode("utf-8")).hexdigest(),16)%10
    (held if h==0 else dev).append({"text":t,"stratum":s,"rem":d.get("id")})
def profile(forms, part):
    fs=set(forms); occ=0; by=collections.Counter(); pos=collections.Counter(); left=collections.Counter(); texts=0
    for d in part:
        toks=tokens_of(d["text"]); hit=False
        for i,tok in enumerate(toks):
            if tok in fs:
                occ+=1; hit=True; by[d["stratum"]]+=1
                pos["initial" if i==0 else ("final" if i==len(toks)-1 else "medial")]+=1
                left["wosi" if i>0 and toks[i-1]=="wosi" else ("initial" if i==0 else "other")]+=1
        if hit: texts+=1
    return {"occurrences":occ,"texts_with_form":texts,"by_stratum":dict(by),"position":dict(pos),"left_context":dict(left)}
gold=json.load(open(f"{KOV}/gold_lexicon.json")); morph=json.load(open(f"{KOV}/gold_morphology.json"))
byform={e["form"]:e for e in gold}; bymorph={e["form"]:e for e in morph}
def forms_of(e):
    s={norm_form(e["form"])}
    for v in e.get("variants") or []: s.add(norm_form(v))
    if e.get("corpus_form"): s.add(norm_form(e["corpus_form"]))
    return sorted(x for x in s if x)
EXCLUDE={"wide":{"wi"},"qo-wi":{"qo"},"-lowi":{"lo","l-o-wi"}}
def lex_entry(f,extra=None):
    e=byform[f]; fs=[x for x in forms_of(e) if x not in EXCLUDE.get(f,set())]
    r={"form":f,"counting_forms":fs,"gloss":e["gloss"],"category":e["category"],"confidence":e["confidence"],
            "sources":[{"author":s["author"],"year":s["year"],"title":s["title"],"pages":s.get("pages")} for s in e["sources"]],
            "evidence_note":e.get("evidence_note"),"corpus_note":e.get("corpus_note"),
            "lexicon_corpus_token_count_registered_basis":e.get("corpus_token_count"),
            "dev":profile(fs,dev),"held":profile(fs,held)}
    if extra: r.update(extra)
    return r
def morph_entry(f,extra=None):
    e=bymorph[f]; fs=[x for x in forms_of(e) if x not in EXCLUDE.get(f,set())]
    r={"form":f,"counting_forms":fs,"function":e["function"],"confidence":e["confidence"],
            "sources":[{"author":s["author"],"year":s["year"],"title":s["title"],"pages":s.get("pages")} for s in e["sources"]],
            "evidence_note":e.get("evidence_note"),"dev":profile(fs,dev),"held":profile(fs,held)}
    if extra: r.update(extra)
    return r
LEX=["ato","at","mẖe","mlo","kdi","lẖ","mk","wide","mte","ste","sem","nbr","abr","asr","tewiseti"]
FORM_MORPH=["-l","-leb","-se","-te","-i","-o","-kwi","-ḫ(e)","-kete"]
FORM_LEX=["qo","kelw"]
TIER2_MORPH=[]
TIER2_LEX=[]
NAME=["wos","sorey","amni","amnpte","apedemk","bedewe","tolkte","qoreti","akine","arome","atiye","npte","pilqe"]
FORMULA_LEX=["tedḫe","terike","yetmde"]
CAND=["soreyi","asoreyi","xolkete","pxolkete","xolkte","wisi"]
EXCLUDED_LEX={
 "kdite":"E-6 attestation floor: zero occurrences on the registered basis in both partitions (audit-completed candidate, Spec 120 amendment B-1)",
 "mkdi":"E-6 attestation floor: zero occurrences on the registered basis in both partitions (audit-completed candidate, Spec 120 amendment B-1)",
 "ked":"E-7 class eligibility: verb (audit-completed candidate, Spec 120 amendment B-1); also zero exact-token occurrences on the registered basis",
 "l-":"E-7 class eligibility: verb; and the freeze caution C-6 homography (its token l is the determiner -l's mass; the two entries are never merged)",
 "st":"freeze caution C-9 (st/ste near-homography; ste is the control); also zero occurrences on the registered basis",
 "tre-":"E-2 confidence probable; verb; zero occurrences","ar":"E-2 confidence probable",
 "are-":"E-2 confidence probable; verb","dm-":"E-2 confidence probable; verb; zero occurrences",
 "dime":"E-2 confidence probable; zero occurrences","ḫre":"E-2 confidence probable",
 "ḫlbi":"E-2 confidence probable; zero occurrences","pwrite":"E-2 confidence probable",
 "tke-":"E-2 confidence probable; verb; zero occurrences","wle":"E-2 confidence probable; zero occurrences",
 "yer":"E-2 confidence probable; zero occurrences","aroẖe-":"E-2 confidence probable; verb; zero occurrences",
 "nse":"E-2 confidence probable","sdk":"E-2 confidence probable; zero occurrences",
 "sḫi":"E-2 confidence probable","tbo":"E-2 confidence probable; category number is outside the E-7 lexical classes",
 "teneke":"E-2 confidence probable; zero occurrences","yireqe":"E-2 confidence probable; zero occurrences",
 "yirewke":"E-2 confidence probable; zero occurrences","ẖr":"E-2 confidence probable",
 "abese":"E-2 confidence probable; zero occurrences","pete":"E-2 confidence probable; zero occurrences",
 "abore":"E-2 confidence probable; zero occurrences",
 "ms":"E-2 confidence probable; deity class feeds the name template only at certain confidence; zero occurrences",
 "nob":"E-2 confidence probable; category people is outside the E-7 lexical classes",
 "qore":"E-7 class eligibility: title (titles feed no control set under the registered rule)",
 "ktke":"E-7 class eligibility: title","pqr":"E-7 class eligibility: title",
 "ant":"E-7 class eligibility: title; and freeze caution C-8 (its variant list includes the control at; see D-124-6)",
 "apote":"E-7 class eligibility: title","pelmos":"E-7 class eligibility: title",
 "ssor":"E-7 class eligibility: title","peseto":"E-7 class eligibility: title",
 "perite":"E-7 class eligibility: title","kisri":"E-7 class eligibility: title; zero occurrences",
 "beloloke":"E-2 confidence probable; title","ḫrpḫe":"E-2 confidence debated; title",
 "qes":"E-2 confidence probable; place class feeds the name template only at certain confidence",
 "sye":"E-2 confidence probable; place; zero occurrences","tebwe":"E-2 confidence probable; place",
 "pẖrs":"E-2 confidence probable; place","pedeme":"E-2 confidence probable; place; zero occurrences",
 "adb":"E-2 confidence probable; zero occurrences","tkk":"E-2 confidence probable; verb; zero occurrences"}
EXCLUDED_MORPH={
 "-b-":"E-4 non-derivation: bound-internal plural marker inside the determiner and pronouns; it does not occur as a whole token standing for itself (Spec 120 audit B-7)",
 "(juxtaposition)":"no counting form: a construction (synthetic genitive by juxtaposition), not a form; nothing to count",
 "-yte":"E-2 confidence debated (the relation's direction is read differently by different scholars); named in gap G-124-1 as a certification candidate",
 "-ke":"E-2 confidence debated (ablative/terminative vs allative readings); named in gap G-124-1 as a certification candidate",
 "-lowi":"E-4 non-derivation: the source's own function text states the composition (determiner -l + copula -o + emphatic -wi)",
 "-wi":"E-2 confidence probable; and E-5 collision: its only counting form wi is the token excluded from wide for homography (D-124-5), so no unambiguous counting form survives",
 "qo-wi":"E-4 non-derivation: the source's own function text states the composition (demonstrative qo + copula)",
 "-bḫ(e)":"E-2 confidence probable; zero occurrences on the registered basis in both partitions",
 "-te (imperative)":"E-2 confidence probable; no distinct counting form (its form is the locative control -te's form)",
 "p-":"E-2 confidence debated; and its counting form b is shared with the excluded -b-",
 "ps-":"E-2 confidence debated; and E-4 non-derivation: the source's own function text states the composition (p- + s-element)",
 "-w":"E-2 confidence probable; no corpus_form filed in the source; its variant counting form xe is shared with -ḫ(e)",
 "m-":"E-2 confidence probable; no corpus_form filed in the source, so its attestation as the negative marker is not separable on this basis",
 "-se (each)":"E-2 confidence debated; no distinct counting form (its form is the genitive control -se's form)"}
FORM_LEX_NOTES={"qo":"gold lexicon, category other; Pass B formative (D-124-1)","kelw":"gold lexicon, category other; Pass B formative (D-124-2)"}
out={"basis":{"corpus":"inscriptions.jsonl, exact-text dedup, distinct texts only","distinct_texts":len(seen),"dev_texts":len(dev),"held_texts":len(held),
  "tokenisation":"lowercase, split [\\s.]+ (pipeline-v2 tokens_of)","matching":"token equals norm_form(headword | any filed variant | filed corpus_form)",
  "norm_form":"NFD diacritic fold + h->x + strip of a leading/trailing hyphen on the form side (operative definition, spec.md sec.3)",
  "example_phrases":"excluded entirely (not in this corpus file)",
  "partition":"SHA-256(text) mod 10 == 0 -> held (freeze v2 / Stage 4.4 rule)","held_by_stratum":dict(collections.Counter(x["stratum"] for x in held)),"dev_by_stratum":dict(collections.Counter(x["stratum"] for x in dev))},
 "lexical_controls":[lex_entry(f) for f in LEX],
 "formative_controls":[morph_entry(f) for f in FORM_MORPH]+[lex_entry(f,{"class_source":FORM_LEX_NOTES[f]}) for f in FORM_LEX],
 "formative_tier2_not_counted":[morph_entry(f,{"tier":"2 (filed, not counted): confidence probable"}) for f in TIER2_MORPH]+[lex_entry(f,{"tier":"2 (filed, not counted): confidence probable; Pass B formative (D-124-2)"}) for f in TIER2_LEX],
 "name_template_controls":[lex_entry(f) for f in NAME],
 "formula_template_controls":[lex_entry(f) for f in FORMULA_LEX],
 "formula_morphology_cross_reference":"tedḫe, terike and yetmde are also entries of the gold morphology; they are filed once, as formula template controls, from their lexicon entries, and are not morphology exclusions. With them, all 26 morphology entries are accounted for: 7 counted controls, 2 tier-2 filings, 14 registered exclusions, 3 formula template controls.",
 "excluded_register":{"lexicon":{f:EXCLUDED_LEX[f] for f in EXCLUDED_LEX},"morphology":{f:EXCLUDED_MORPH[f] for f in EXCLUDED_MORPH}},
 "amendment":{"task":"T010 gap-closure amendment","date":"2026-12-28","closer":"G-124-1 closer 1 (acquisition: Rilly 2010)",
        "record":"gap-closure-amendment-2026-12-28.md","amends":"control-inventory-2026-12-07.json",
        "gold_lexicon_sha256":"783273c390782e955d61e964e72204f285bb11e1de39600e7c9c2d724142d835",
        "gold_morphology_sha256":"a9759ef2d1181d29d70a1d2c8957b97e84b291510fb910d99dbd6cdec02d7af7",
        "inscriptions_sha256":"1e91e3a0c52626482bc4015b597df862e7818602dab48a7e870240ab2e567bc4",
        "certified":["-ḫ(e)","-kete","kelw"]},
 "gap":{"id":"G-124-1","class":"formative","counted":len(FORM_MORPH)+len(FORM_LEX),"required":10,
        "tier2_filed_not_counted":len(TIER2_MORPH)+len(TIER2_LEX),
        "statement":"CLOSED by this amendment (T010, 2026-12-28): the three tier-2 entries were certified at certain confidence from Rilly 2010's published morphology by gold-file amendment under the custody discipline (closer 1) and are counted; the counted formative inventory is 11 against the registered floor of 10, and KC-1 clears (see gap-closure-amendment-2026-12-28.md)"},
 "candidates":[{"form":f,"dev":profile([f],dev),"held":profile([f],held)} for f in CAND]}
json.dump(out,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
for sec in ["lexical_controls","formative_controls","formative_tier2_not_counted","name_template_controls","formula_template_controls"]:
    tot=0; toth=0
    for e in out[sec]: tot+=e["dev"]["occurrences"]; toth+=e["held"]["occurrences"]; print(sec,e["form"],e["counting_forms"],"dev",e["dev"]["occurrences"],"held",e["held"]["occurrences"])
    print(sec,"POOLED DEV",tot,"POOLED HELD",toth)
for c in out["candidates"]: print("CAND",c["form"],c["dev"]["occurrences"],c["held"]["occurrences"])
print("excluded lex",len(EXCLUDED_LEX),"excluded morph",len(EXCLUDED_MORPH))
print("accounted lex",len(LEX)+len(FORM_LEX)+len(TIER2_LEX)+len(NAME)+len(FORMULA_LEX)+len(EXCLUDED_LEX),"of",len(gold))
print("accounted morph",len(FORM_MORPH)+len(TIER2_MORPH)+len(EXCLUDED_MORPH),"of",len(morph))
