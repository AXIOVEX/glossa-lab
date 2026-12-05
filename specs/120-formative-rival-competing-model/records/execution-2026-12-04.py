#!/usr/bin/env python3
"""Spec 120 execution — exactly as registered in spec.md sec.4/5.
Fits rival templates on the development partition only, self-checks
(sec.5), then scores the six candidates on the held partition only.
Basis: spec.md sec.3. Null: B=999, seed 12001. Bar: >=3 held occ.,
penalized margin >=10 nats, margin > null 99th percentile."""
import json, hashlib, re, collections, math, random, sys, unicodedata
KOV="/home/tpierson/.syncyard/worktrees/glossa/glossa-custody/spec097/meroitic-kovetsky-src/data"
def norm_form(f):
    f=unicodedata.normalize("NFD",f.lower()); f="".join(c for c in f if unicodedata.category(c)!="Mn")
    return f.replace("h","x").strip("-")
def tokens_of(text): return [t for t in re.split(r"[\s.]+", text.lower()) if t and not t.startswith("#")]
STRATA={"funerary":"funerary","royal or temple (stela, wall, cartouche, label)":"royal_temple","document (ostracon, papyrus, wood, vessel)":"document","graffito":"graffito"}
STRATUM_CATS=["funerary","royal_temple","document","graffito","other"]
POS_CATS=["initial","medial","final"]; LEFT_CATS=["initial","wosi","other"]
seen={}
for line in open(f"{KOV}/inscriptions.jsonl",encoding="utf-8"):
    d=json.loads(line); t=(d.get("text") or "").strip()
    if t and t not in seen: seen[t]=d
dev=[]; held=[]
for t,d in seen.items():
    s=STRATA.get(d.get("kind","?"),"other")
    h=int(hashlib.sha256(t.encode("utf-8")).hexdigest(),16)%10
    (held if h==0 else dev).append({"text":t,"stratum":s})
def occ_features(forms, part):
    fs=set(forms); out=[]
    for d in part:
        toks=tokens_of(d["text"])
        for i,tok in enumerate(toks):
            if tok in fs:
                out.append((d["stratum"], "initial" if i==0 else ("final" if i==len(toks)-1 else "medial"),
                            "initial" if i==0 else ("wosi" if toks[i-1]=="wosi" else "other")))
    return out
gold=json.load(open(f"{KOV}/gold_lexicon.json")); morph=json.load(open(f"{KOV}/gold_morphology.json"))
byform={e["form"]:e for e in gold}; bymorph={e["form"]:e for e in morph}
EXCLUDE={"wide":{"wi"},"qo-wi":{"qo"},"-lowi":{"lo","l-o-wi"}}
def forms_of(e, key):
    s={norm_form(e["form"])}
    for v in e.get("variants") or []: s.add(norm_form(v))
    if e.get("corpus_form"): s.add(norm_form(e["corpus_form"]))
    return sorted(x for x in s if x and x not in EXCLUDE.get(key,set()))
SETS={
 "R-LEX": [forms_of(byform[f],f) for f in ["ato","at","mẖe","mlo","kdi","lẖ","mk","wide","mte","ste","sem","nbr"]],
 "R-FORM": [forms_of(bymorph[f],f) for f in ["-l","-leb","-b-","-se","-te","-i","-o","-lowi","-kwi","qo-wi"]],
 "R-NAME": [forms_of(byform[f],f) for f in ["wos","sorey","amni","amnpte","apedemk","bedewe","tolkte","qoreti"]],
 "R-FORMULA": [forms_of(byform[f],f) for f in ["tedḫe","terike","yetmde"]]+[forms_of(bymorph["-kete"],"-kete")],
}
def template(feats):
    dists=[]
    for idx,cats in enumerate([STRATUM_CATS,POS_CATS,LEFT_CATS]):
        c=collections.Counter(f[idx] for f in feats); tot=sum(c.values())
        dists.append({cat:(c.get(cat,0)+1)/(tot+len(cats)) for cat in cats})
    return dists
def ll(dists, feats): return sum(math.log(dists[i][f[i]]) for f in feats for i in range(3))
templates={}
for rival, sets in SETS.items():
    feats=[]
    for fs in sets: feats += occ_features(fs, dev)
    templates[rival]=template(feats)
    print(rival,"dev pooled occ",len(feats), flush=True)
# R-SEG remainder profiles (dev)
all_dev_counts=collections.Counter()
for d in dev: all_dev_counts.update(tokens_of(d["text"]))
PREFIXES=["ps","a","p"]; SUFFIXES=["kete","te","se","wi","l","o","i"]
def seg_template(form):
    cands=[]
    for p in PREFIXES:
        if form.startswith(p) and len(form)>len(p): cands.append(form[len(p):])
    for s in SUFFIXES:
        if form.endswith(s) and len(form)>len(s): cands.append(form[:-len(s)])
    for r in cands:
        if all_dev_counts.get(r,0) >= 10:
            return template(occ_features([r],dev)), r
    uniform=[{c:1/len(cats) for c in cats} for cats in [STRATUM_CATS,POS_CATS,LEFT_CATS]]
    return uniform, None
# sec.5 self-check
selfcheck={}
for rival, sets in SETS.items():
    feats=[]
    for fs in sets: feats += occ_features(fs, held)
    if len(feats) >= 10:
        scores={r: ll(templates[r], feats) for r in templates}
        best=max(scores, key=scores.get)
        selfcheck[rival]={"held_occ":len(feats),"best_under":best,"pass":best==rival,"scores":scores}
        print("SELFCHECK",rival,len(feats),best,"PASS" if best==rival else "FAIL", flush=True)
    else:
        selfcheck[rival]={"held_occ":len(feats),"pass":None,"note":"below 10 pooled held occurrences; self-check not applicable under sec.5"}
        print("SELFCHECK",rival,len(feats),"NOT APPLICABLE", flush=True)
if any(v.get("pass") is False for v in selfcheck.values()):
    json.dump({"selfcheck":selfcheck,"outcome":"KC-2 STOP"}, open(sys.argv[1],"w"), indent=1)
    print("KC-2 STOP"); sys.exit(2)
# pooled held triples for the null
pool=[]
for sets in SETS.values():
    for fs in sets: pool += occ_features(fs, held)
CAND=["soreyi","asoreyi","xolkete","pxolkete","xolkte","wisi"]
cand_held={f: occ_features([f], held) for f in CAND}
for f in CAND: pool += cand_held[f]
rng=random.Random(12001)
results=[]
for f in CAND:
    feats=cand_held[f]
    seg_dists, remainder = seg_template(f)
    scores={r: ll(templates[r], feats) for r in templates}
    scores["R-SEG"]=ll(seg_dists, feats) - 2.0
    ranked=sorted(scores.items(), key=lambda kv:-kv[1])
    margin=ranked[0][1]-ranked[1][1] if len(feats)>0 else 0.0
    null=[]
    for b in range(999):
        sample=[pool[rng.randrange(len(pool))] for _ in feats]
        s2={r: ll(templates[r], sample) for r in templates}
        s2["R-SEG"]=ll(seg_dists, sample) - 2.0
        r2=sorted(s2.values(), reverse=True); null.append(r2[0]-r2[1])
    null.sort()
    # AMENDED 2026-12-05 (audit B-2/C-2): the filed line used index int(0.99*len(null))-1
    # (989th smallest of 999, ~98.9th percentile). Corrected to the nearest-rank 99th
    # percentile (990th smallest). Filed soreyi p99 8.5057; corrected 8.5148. The bar was
    # biased slightly easier as filed; the outcome is unchanged (see records/amendment-2026-12-05.md).
    import math as _math; p99=null[_math.ceil(0.99*len(null))-1] if null else 0.0
    supported = len(feats)>=3 and margin>=10.0 and margin>p99
    results.append({"form":f,"held_occurrences":len(feats),"scores":scores,"best_rival":ranked[0][0],
      "second_rival":ranked[1][0],"penalized_margin":margin,"null_p99":p99,
      "seg_remainder":remainder,"outcome":(ranked[0][0] if supported else "UNRESOLVED"),
      "insufficient_held_data": len(feats)<3})
    print(f, len(feats), ranked[0][0], round(margin,3), "p99", round(p99,3), results[-1]["outcome"], flush=True)
json.dump({"basis":"spec.md sec.3","seed":12001,"B":999,"selfcheck":selfcheck,"results":results}, open(sys.argv[1],"w"), indent=1, ensure_ascii=False)
print("DONE")
