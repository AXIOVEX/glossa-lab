#!/usr/bin/env python3
"""Spec 124 TC-124-05 (execution reproduction; execution landing only).

Re-runs the filed execution (records/execution-2026-12-28.py) against
the amended inventory and the pinned custody objects and verifies
that the filed results reproduce in parsed content: templates as
fitted, self-check results as filed, and per candidate the best and
second rivals, penalized margin, null percentile by the registered
nearest-rank estimator, and the outcome the bar produces (or the
registered insufficient-data / unvalidated-best-rival outcome). It
also verifies that the filed outcome record
(records/execution-outcome-2026-12-28.md) discharges RD-1..RD-6 item
by item and that its per-candidate figures match the results JSON.

Scope, stated plainly (the tc124-checks.py honesty discipline): this
check proves the filed execution reproduces from its filed script
over the pinned objects, and that the outcome record's discharge is
complete and consistent with the results. It does not prove the
registration's design is the only defensible one; that is the
registration's own claim, falsifiable on its face."""
import json, os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ((" :: " + detail) if detail else ""))
    if not cond: fails.append(name)

filed = json.load(open(os.path.join(HERE, "execution-results-2026-12-28.json"), encoding="utf-8"))
with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as tf:
    tmp = tf.name
r = subprocess.run([sys.executable, os.path.join(HERE, "execution-2026-12-28.py"), tmp],
                   capture_output=True, text=True)
check("TC-124-05 execution reruns", r.returncode == 0, r.stderr[-300:] if r.returncode else "")
rerun = json.load(open(tmp, encoding="utf-8"))
check("TC-124-05 reproduction (parsed content equal)", rerun == filed)
check("TC-124-05 pins asserted", filed["basis"]["gold_lexicon_sha256"].startswith("783273c3")
      and filed["basis"]["gold_morphology_sha256"].startswith("a9759ef2")
      and filed["basis"]["corpus_sha256"].startswith("1e91e3a0"))
check("TC-124-05 stream and null size", filed["seed"] == 12401 and filed["B"] == 999)
fit = filed["templates_fitted"]
check("TC-124-05 templates as fitted", (fit["R-LEX"]["pooled_dev_occurrences"], fit["R-FORM"]["pooled_dev_occurrences"],
      fit["R-NAME"]["pooled_dev_occurrences"], fit["R-FORMULA"]["pooled_dev_occurrences"]) == (643, 199, 200, 6),
      str({k: v["pooled_dev_occurrences"] for k, v in fit.items()}))
sc = filed["selfcheck"]
check("TC-124-05 self-check as filed", sc["R-LEX"]["pass"] and sc["R-FORM"]["pass"] and sc["R-NAME"]["pass"]
      and sc["R-FORMULA"]["applicable"] is False and sc["R-FORMULA"]["held_occ"] == 0)
res = {r["form"]: r for r in filed["results"]}
check("TC-124-05 six candidates in measurement-set order",
      [r["form"] for r in filed["results"]] == ["soreyi", "asoreyi", "xolkete", "pxolkete", "xolkte", "wisi"])
check("TC-124-05 all outcomes UNRESOLVED", all(r["outcome"] == "UNRESOLVED" for r in res.values()))
check("TC-124-05 soreyi cause is the F-9 rule", "not self-checkable" in res["soreyi"]["cause"]
      and res["soreyi"]["best_rival"] == "R-FORMULA" and res["soreyi"]["held_occurrences"] == 10)
check("TC-124-05 zero-held artefact rule (F-7)", all(res[f]["best_rival"] is None and res[f]["second_rival"] is None
      and res[f]["penalized_margin"] is None and res[f]["null_p99"] is None for f in ("pxolkete", "wisi")))
check("TC-124-05 insufficient-data causes", all("insufficient held data" in res[f]["cause"]
      for f in ("asoreyi", "xolkete", "xolkte")))

outcome = open(os.path.join(HERE, "execution-outcome-2026-12-28.md"), encoding="utf-8").read()
for rd in ("RD-1", "RD-2", "RD-3", "RD-4", "RD-5", "RD-6"):
    check(f"TC-124-05 outcome record discharges {rd}", f"**{rd}" in outcome and "discharged" in outcome.split(f"**{rd}")[1][:200])
for f, r in res.items():
    if r["penalized_margin"] is not None:
        check(f"TC-124-05 outcome figures match results: {f}",
              f"{r['penalized_margin']:.2f}" in outcome and f"{r['null_p99']:.2f}" in outcome)
print("RESULT:", "FAIL " + str(fails) if fails else "ALL PASS")
sys.exit(1 if fails else 0)
