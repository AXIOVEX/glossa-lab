#!/usr/bin/env python3
"""TC-120-01..05 checks over the Spec 120 package and inventory.
Run from the spec directory. Exit 0 iff all checks pass."""
import json, pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
spec = (root/"spec.md").read_text()
claims_md = (root/"claims.md").read_text()
inv = json.loads((root/"records/control-inventory-2026-12-04.json").read_text())
bundle = json.loads((root/"aee-claims.json").read_text())
ok = True
def check(name, cond):
    global ok
    print(("PASS" if cond else "FAIL"), name)
    ok = ok and cond
# TC-120-01 package form
ids_md = re.findall(r"\*\*(C120-\d) —", claims_md)
ids_json = [c["id"] for c in bundle["claims"]]
check("TC-120-01 ids/order", ids_md == ids_json == [f"C120-{i}" for i in range(1,7)])
check("TC-120-01 falsifiers", all(c["falsification_tests"] for c in bundle["claims"]) and claims_md.count("*Falsifier:*") == 6 and claims_md.count("*Does not establish:*") == 6)
check("TC-120-01 spec sections", all(s in spec for s in ["M-1", "corrected measurement basis", "competing-model test", "self-check", "Kill criteria", "consequence path", "Non-interference"]))
# TC-120-02 inventory form
lex, form = inv["lexical_controls"], inv["formative_controls"]
check("TC-120-02 counts", len(lex) >= 10 and len(form) >= 10)
check("TC-120-02 provenance", all(e["sources"] and e["confidence"] and e["counting_forms"] and e["dev"] and e["held"] for e in lex+form))
cand = {c["form"] for c in inv["candidates"]}
check("TC-120-02 no candidate is a control", not (cand & {e["form"] for e in lex+form}))
inv_md = (root/"records/control-inventory-2026-12-04.md").read_text()
check("TC-120-02 disagreements", all(f"D-{i}" in inv_md for i in range(1,11)))
# TC-120-03 basis form
b = inv["basis"]
check("TC-120-03 basis", b["distinct_texts"] == 368 and b["dev_texts"] == 335 and b["held_texts"] == 33 and "excluded" in b["example_phrases"])
filed_dev = {"soreyi":137,"asoreyi":23,"xolkete":23,"pxolkete":20,"xolkte":16,"wisi":10}
filed_held = {"soreyi":10,"asoreyi":2,"xolkete":1,"pxolkete":0,"xolkte":2,"wisi":0}
check("TC-120-03 candidate dev reproduction", all(c["dev"]["occurrences"] == filed_dev[c["form"]] for c in inv["candidates"]))
check("TC-120-03 candidate held reproduction", all(c["held"]["occurrences"] == filed_held[c["form"]] for c in inv["candidates"]))
# TC-120-04 test form
check("TC-120-04 frozen bar", all(s in spec for s in ["10 nats", "B = 999", "seed **12001**", "UNRESOLVED", "R-SEG", "R-FORM", "R-FORMULA", "R-NAME", "R-LEX"]))
# TC-120-05 non-interference
check("TC-120-05 screen citation", "never cited as a" in spec and "two-rival screen" in spec)
check("TC-120-05 reserve not consumed", "not designated" in spec and "not consumed" in spec)
sys.exit(0 if ok else 1)
