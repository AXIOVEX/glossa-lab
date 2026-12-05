#!/usr/bin/env python3
"""Spec 120 inventory builder v2. Counting basis (corrected, registered):
distinct texts from inscriptions.jsonl only (example phrases excluded);
tokens_of tokenisation (lowercase, split [\\s.]+); a token matches a
control iff it equals norm_form of the headword, of any filed variant,
or of the filed corpus_form (norm_form = pipeline-v2's: diacritic fold
+ h->x). Partition: SHA-256(text) mod 10 == 0 -> held (freeze v2)."""
import json, hashlib, re, collections, sys, unicodedata
KOV="/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/data"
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
def lex_entry(f):
    e=byform[f]; fs=[x for x in forms_of(e) if x not in EXCLUDE.get(f,set())]
    return {"form":f,"counting_forms":fs,"gloss":e["gloss"],"category":e["category"],"confidence":e["confidence"],
            "sources":[{"author":s["author"],"year":s["year"],"title":s["title"],"pages":s.get("pages")} for s in e["sources"]],
            "evidence_note":e.get("evidence_note"),"corpus_note":e.get("corpus_note"),
            "lexicon_corpus_token_count_as_filed":e.get("corpus_token_count"),
            "dev":profile(fs,dev),"held":profile(fs,held)}
def morph_entry(f):
    e=bymorph[f]; fs=[x for x in forms_of(e) if x not in EXCLUDE.get(f,set())]
    return {"form":f,"counting_forms":fs,"function":e["function"],"confidence":e["confidence"],
            "sources":[{"author":s["author"],"year":s["year"],"title":s["title"],"pages":s.get("pages")} for s in e["sources"]],
            "evidence_note":e.get("evidence_note"),"dev":profile(fs,dev),"held":profile(fs,held)}
LEX=["ato","at","mẖe","mlo","kdi","lẖ","mk","wide","mte","ste","sem","nbr"]
FORM=["-l","-leb","-b-","-se","-te","-i","-o","-lowi","-kwi","qo-wi"]
NAME=["wos","sorey","amni","amnpte","apedemk","bedewe","tolkte","qoreti"]
FORMULA_LEX=["tedḫe","terike","yetmde"]
CAND=["soreyi","asoreyi","xolkete","pxolkete","xolkte","wisi"]
out={"basis":{"corpus":"inscriptions.jsonl, exact-text dedup, distinct texts only","distinct_texts":len(seen),"dev_texts":len(dev),"held_texts":len(held),
  "tokenisation":"lowercase, split [\\s.]+ (pipeline-v2 tokens_of)","matching":"token equals norm_form(headword | any filed variant | filed corpus_form)",
  "norm_form":"NFD diacritic fold + h->x (pipeline-v2 norm_form; M-15 lossy-h note carried)","example_phrases":"excluded entirely (not in this corpus file)",
  "partition":"SHA-256(text) mod 10 == 0 -> held (freeze v2 / Stage 4.4 rule)","held_by_stratum":dict(collections.Counter(x["stratum"] for x in held)),"dev_by_stratum":dict(collections.Counter(x["stratum"] for x in dev))},
 "lexical_controls":[lex_entry(f) for f in LEX],
 "formative_controls":[morph_entry(f) for f in FORM],
 "name_template_controls":[lex_entry(f) for f in NAME],
 "formula_template_controls":[lex_entry(f) for f in FORMULA_LEX]+[morph_entry("-kete")],
 "candidates":[{"form":f,"dev":profile([f],dev),"held":profile([f],held)} for f in CAND]}
json.dump(out,open(sys.argv[1],"w"),indent=1,ensure_ascii=False)
for sec in ["lexical_controls","formative_controls","name_template_controls","formula_template_controls"]:
    tot=0
    for e in out[sec]: tot+=e["dev"]["occurrences"]; print(sec,e["form"],e["counting_forms"],"dev",e["dev"]["occurrences"],"held",e["held"]["occurrences"])
    print(sec,"POOLED DEV",tot)
for c in out["candidates"]: print("CAND",c["form"],c["dev"]["occurrences"],c["held"]["occurrences"])
print("M6 recount -l dev:", [e["dev"]["occurrences"] for e in out["formative_controls"] if e["form"]=="-l"])
