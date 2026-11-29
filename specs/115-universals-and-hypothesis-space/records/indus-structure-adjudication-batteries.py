#!/usr/bin/env python3
"""Spec 115 Part 3 — adjudication batteries B1-B4 (tasks.md T101).

Executes the batteries registered in
records/indus-structure-adjudication-design-2026-11-28.md §3
under the frozen decision rule of its §5, on the registered
seeds. The conformance preflight of design §4 has already
PASSED in full (records/
indus-structure-adjudication-preflight-execution-2026-11-28.md);
this harness re-verifies the machinery identity (PF-0 form)
as a run-time guard and aborts if it fails.

The quantity under adjudication is A3 alone, computed by the
frozen rev2 family_a_stats (imported unmodified after its
SHA-256 pin verifies). A4 is never computed as a decision
quantity here and is never described as bigram mutual
information; A3 and A4 are algebraically linked and are not
two measurements (design §0, Round Q correction).

Registered mode is --replicates 20 (the default). Any other
replicate count is a smoke run: legs execute, verdicts are
labelled SMOKE and no adjudication outcome is filed.

Exit code 0 iff the run completes and writes its output
JSON. The verdict lives in the JSON file and in the
execution record, not in the exit code (wrapper success is
not the verdict). Exit 1 on a machinery abort (pin mismatch
or machinery-identity failure), with the abort filed in the
output JSON.
"""
import argparse, hashlib, importlib.util, json, os, random
import statistics, sys, time
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
WT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))
CUSTODY = os.environ.get(
    "GLOSSA_CUSTODY",
    "/home/tpierson/.syncyard/worktrees/glossa/glossa-custody")
REV2 = os.path.join(HERE, "..", "..", "110-obfuscation-hypothesis",
                    "records", "obfuscation-harness-rev2.py")
SEG = os.path.join(HERE, "indus-structure-adjudication-seg-synth.py")

FILED_A3 = 0.5970562957575319
BAND_MIN = 0.42953676548293834
BAND_MAX = 0.4540770886977486
GAP = FILED_A3 - BAND_MAX          # 0.1429792070597833 as filed
MACHINERY_TOL = 1e-12              # design §1 machinery-identity tolerance
VORD_SEED = 32511                  # battery-transformation base 32501+,
                                   # offset 10 (B2-c uses offsets 1..5)

PINS = {
    REV2: "c5e319137111ca5fc166e8078352dac97251dcbf6b9c268b69a47ef4c85f911f",
    os.path.join(CUSTODY, "spec110-rev/raw-output-rev2.json"):
        "64e21aa9fee930d4b9fd351a5e1c997d8033d5e859afbfab37e7fb6da46a3e79",
    os.path.join(CUSTODY, "spec110-rev/gate-output-rev2.json"):
        "53c2af448245003e70f644abbaa949144c5feaa396f4845cc24dfc354d76540c",
    os.path.join(CUSTODY, "spec105/indus-derivation.json"):
        "84476daa3a1d9ded33ee7c3eeaffb29fac0290ecf3507873206d4d60ac8b948b",
    os.path.join(CUSTODY, "spec105/indus-reserve.json"):
        "bfbe79cb2d2d7c131fb0e2c7cc8004995d36af6c3e4cc5b1cdb5bb5ed29930ff",
    os.path.join(CUSTODY, "spec105/meroitic.json"):
        "a8f551e5cc5264decbc2c01d7ee924740245ce8cbeca6b4b7f776e88a3920fb7",
    os.path.join(CUSTODY, "spec105/sources/indus_corpus_2.csv"):
        "62d14d2bebf7c2c80d98a2958e75ec52bff3f240ff3f5e85d1f7f40cbe28218e",
}


def sha256_file(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def chunk_cyclic(stream, offset, lengths):
    S = len(stream)
    pos = offset % S
    out = []
    for L in lengths:
        out.append([stream[(pos + k) % S] for k in range(L)])
        pos += L
    return out


def chunk_linear(tokens, lengths):
    out, pos = [], 0
    for L in lengths:
        out.append(list(tokens[pos:pos + L]))
        pos += L
    assert pos == len(tokens), (pos, len(tokens))
    return out


def subset_sum_choice(lengths, P):
    """One sub-multiset of `lengths` summing exactly to P, chosen
    deterministically in filed order (suffix-bitset reconstruction),
    or None if P is not a subset sum."""
    n = len(lengths)
    suff = [1] * (n + 1)
    for k in range(n - 1, -1, -1):
        suff[k] = suff[k + 1] | (suff[k + 1] << lengths[k])
    if not (suff[0] >> P) & 1:
        return None
    chosen, rem = [], P
    for k, L in enumerate(lengths):
        if rem == 0:
            break
        if rem >= L and (suff[k + 1] >> (rem - L)) & 1:
            chosen.append(L)
            rem -= L
    return chosen if rem == 0 else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--replicates", type=int, default=20,
                    help="registered value is 20; anything else is a smoke run")
    ap.add_argument("--out", default=os.path.join(
        HERE, "indus-structure-adjudication-batteries-output.json"))
    a = ap.parse_args()
    n = a.replicates
    registered = (n == 20)
    t0 = time.time()

    def say(msg):
        stamp = time.strftime("%H:%M:%SZ", time.gmtime())
        print(f"[{stamp}] {msg}", flush=True)

    out = {"spec": "115-part3-batteries", "registered_run": registered,
           "replicates": n, "t_start": time.strftime(
               "%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "filed": {"indus_A3": FILED_A3, "band": [BAND_MIN, BAND_MAX],
                     "excursion_gap": GAP},
           "legs": {}}

    def finish(code):
        out["elapsed_s"] = round(time.time() - t0, 1)
        with open(a.out, "w") as fh:
            json.dump(out, fh, indent=1)
        say(f"output filed: {a.out} ({out['elapsed_s']}s)")
        return code

    # ---- pins -------------------------------------------------------------
    pin_bad = {p: sha256_file(p) for p in PINS
               if sha256_file(p) != PINS[p]}
    gate = json.load(open(os.path.join(
        CUSTODY, "spec110-rev/gate-output-rev2.json")))
    extra_pins = {
        "latin_dbg": (sha256_file(os.path.join(
            CUSTODY, "spec107/de-bello-gallico-gutenberg-218.txt")),
            gate["pins"]["latin_dbg"]),
        "phase100": (sha256_file(os.path.join(
            WT, "outputs/phase100_full_corpus.json")),
            gate["pins"]["phase100"]),
    }
    extra_bad = {k: v for k, v in extra_pins.items() if v[0] != v[1]}
    out["pins"] = {"verified": not pin_bad and not extra_bad,
                   "mismatches": list(pin_bad) + list(extra_bad)}
    if pin_bad or extra_bad:
        out["run"] = "ABORTED (pin mismatch)"
        return finish(1)
    say("pins verified (rev2 harness, custody inputs, latin, phase100)")

    m = load_mod("rev2", REV2)
    seg = load_mod("segsynth", SEG)

    ind_seqs, ind_sites = m.load_indus()
    ind_lengths = [len(q) for q in ind_seqs]
    total_tokens = sum(ind_lengths)
    a3_here = m.family_a_stats(ind_seqs)["A3"]
    out["machinery_identity"] = {"indus_A3_recomputed": a3_here,
                                 "deviation": abs(a3_here - FILED_A3)}
    if abs(a3_here - FILED_A3) > MACHINERY_TOL:
        out["run"] = "ABORTED (machinery identity)"
        return finish(1)
    say(f"machinery identity: Indus A3 recomputed {a3_here!r} "
        f"(deviation {abs(a3_here - FILED_A3):.2e})")

    mer_seqs = m.load_meroitic()
    lat_words = m.load_latin()
    lat_stream = [ch for w in lat_words for ch in w]
    mer_stream = [s for q in mer_seqs for s in q]
    say(f"streams: latin {len(lat_stream)} letters / "
        f"meroitic {len(mer_stream)} signs; indus {len(ind_seqs)} seqs / "
        f"{total_tokens} tokens")

    # ================= B1 — observation-unit ==============================
    say("B1: observation-unit battery")
    b1 = {}
    for fam, stream, tag in (("B1-a_CHAR-SEG", lat_stream, "b1a"),
                             ("B1-c_MER-CHUNK", mer_stream, "b1c")):
        a3s = []
        for i in range(1, n + 1):
            rng = random.Random(f"s115-adj-{tag}-{i}")
            lens = ind_lengths[:]
            rng.shuffle(lens)
            seqs = chunk_cyclic(stream, (i - 1) * total_tokens, lens)
            a3s.append(m.family_a_stats(seqs)["A3"])
        rc = sum(1 for x in a3s if x >= FILED_A3)
        b1[fam] = {"A3": a3s, "reach_count": rc,
                   "reaches": (rc >= 10) if registered else None}
        say(f"  {fam}: reach {rc}/{n} "
            f"(A3 min {min(a3s):.4f} / max {max(a3s):.4f})")
    a3s, draws = [], []
    for i in range(1, n + 1):
        seqs, info = seg.build_seg_synth_corpus(
            f"s115-adj-b1b-{i}", 372, ind_lengths)
        assert info["stem_draws"] == info["used_stems"]
        draws.append(info["stem_draws"])
        a3s.append(m.family_a_stats(seqs)["A3"])
    rc = sum(1 for x in a3s if x >= FILED_A3)
    b1["B1-b_SEG-SYNTH"] = {"A3": a3s, "reach_count": rc,
                            "reaches": (rc >= 10) if registered else None,
                            "stem_draws": draws}
    say(f"  B1-b_SEG-SYNTH: reach {rc}/{n} "
        f"(A3 min {min(a3s):.4f} / max {max(a3s):.4f})")
    if registered:
        ra = b1["B1-a_CHAR-SEG"]["reaches"]
        rb = b1["B1-b_SEG-SYNTH"]["reaches"]
        rc_ = b1["B1-c_MER-CHUNK"]["reaches"]
        if rb or (ra and rc_):
            b1["verdict"] = "EXPLAINS"
        elif not (ra or rb or rc_):
            b1["verdict"] = "DOES NOT EXPLAIN"
        else:
            # All three families ran; the inventory-matched leg did
            # not reach and exactly one real-system leg reached, so
            # the registered EXPLAINS condition is unmet. Filed as
            # DOES NOT EXPLAIN with the pattern named (design §3 B1
            # rule read with §5's exhaustiveness requirement).
            b1["verdict"] = "DOES NOT EXPLAIN"
            b1["rule_note"] = (
                "Reach pattern not enumerated verbatim in design §3 "
                "B1: B1-b ran and did not reach; exactly one of "
                "B1-a/B1-c reached. The EXPLAINS condition (B1-b "
                "reaches, or both real-system legs reach) is unmet "
                "and all three families ran, so the battery is filed "
                "DOES NOT EXPLAIN with this pattern on its face.")
        say(f"B1 verdict: {b1['verdict']}")
    out["legs"]["B1"] = b1

    # ================= B2 — length (matched multiset) =====================
    say("B2: length battery")
    b2 = {"streams": {}}
    # subset-sum feasibility over the Indus length multiset (shared)
    for name, stream, native in (
            ("latin", lat_stream, lat_words),
            ("meroitic", mer_stream, mer_seqs)):
        native_sums, s = set(), 0
        for q in native:
            s += len(q)
            native_sums.add(s)
        P = None
        for cand in range(total_tokens - (total_tokens % 30), 0, -30):
            if cand in native_sums and \
                    subset_sum_choice(ind_lengths, cand) is not None:
                P = cand
                break
        if P is None:
            b2["streams"][name] = {"void": True,
                                   "reason": "no prefix consumable by "
                                             "all four compositions"}
            say(f"  B2-a {name}: VOID (no consumable prefix)")
            continue
        m_alpha = subset_sum_choice(ind_lengths, P)
        prefix = stream[:P]
        k = 0
        acc = 0
        while acc < P:
            acc += len(native[k])
            k += 1
        delta_seqs = [list(q) for q in native[:k]]
        med = {}
        comp_a3 = {}
        for comp in ("alpha_indus", "beta_len10", "gamma_len3",
                     "delta_native"):
            a3list = []
            for i in range(1, n + 1):
                if comp == "alpha_indus":
                    rng = random.Random(f"s115-adj-b2a-{i}")
                    lens = m_alpha[:]
                    rng.shuffle(lens)
                    sq = chunk_linear(prefix, lens)
                elif comp == "beta_len10":
                    sq = chunk_linear(prefix, [10] * (P // 10))
                elif comp == "gamma_len3":
                    sq = chunk_linear(prefix, [3] * (P // 3))
                else:
                    sq = delta_seqs
                a3list.append(m.family_a_stats(sq)["A3"])
            comp_a3[comp] = a3list
            med[comp] = statistics.median(a3list)
        moves = {}
        comps = list(med)
        for x in range(len(comps)):
            for y in range(x + 1, len(comps)):
                moves[f"{comps[x]}|{comps[y]}"] = abs(
                    med[comps[x]] - med[comps[y]])
        directional = any(
            med["alpha_indus"] >= BAND_MAX
            and BAND_MIN <= med[c] <= BAND_MAX
            and med["alpha_indus"] - med[c] >= GAP
            for c in ("beta_len10", "gamma_len3", "delta_native"))
        b2["streams"][name] = {
            "P": P, "m_alpha_size": len(m_alpha),
            "prefix_multiset_sha256": hashlib.sha256(
                json.dumps(sorted(prefix)).encode()).hexdigest(),
            "prefix_sha256": hashlib.sha256(
                json.dumps(prefix).encode()).hexdigest(),
            "medians": med, "pairwise_median_moves": moves,
            "directional_condition": directional,
            "A3": comp_a3}
        say(f"  B2-a {name}: P={P} medians=" +
            json.dumps({k2: round(v, 4) for k2, v in med.items()}) +
            f" directional={directional}")
    # B2-b generator length perturbation
    comp_lens = {
        "exact": ind_lengths,
        "halved": [(L + 1) // 2 if L >= 2 else L for L in ind_lengths],
        "doubled": [2 * L for L in ind_lengths],
    }
    b2b = {}
    for comp, lens in comp_lens.items():
        a3list = []
        for i in range(1, n + 1):
            sq, _s, _info = m.build_profile_corpus(
                f"s115-adj-b2b-{i}", 372, lens)
            a3list.append(m.family_a_stats(sq)["A3"])
        b2b[comp] = {"A3": a3list, "median": statistics.median(a3list)}
        say(f"  B2-b {comp}: median A3 {b2b[comp]['median']:.4f}")
    b2["B2-b"] = b2b
    b2b_leaves = (not (BAND_MIN <= b2b["halved"]["median"] <= BAND_MAX)
                  or not (BAND_MIN <= b2b["doubled"]["median"]
                          <= BAND_MAX))
    b2["B2-b_leaves_band"] = b2b_leaves
    # B2-c machinery check
    tokens = [s for q in ind_seqs for s in q]
    c_a3 = []
    for i in range(1, 6):
        rng = random.Random(32501 + i)
        perm = tokens[:]
        rng.shuffle(perm)
        c_a3.append(m.family_a_stats(
            chunk_linear(perm, ind_lengths))["A3"])
    b2c_ok = all(x > BAND_MAX for x in c_a3)
    b2["B2-c"] = {"A3": c_a3, "machinery_ok": b2c_ok}
    say(f"  B2-c machinery check: {['%.4f' % x for x in c_a3]} ok={b2c_ok}")
    if registered:
        a_explains = any(st.get("directional_condition")
                         for st in b2["streams"].values())
        void_streams = [nm for nm, st in b2["streams"].items()
                        if st.get("void")]
        all_moves = [v for st in b2["streams"].values()
                     if not st.get("void")
                     for v in st["pairwise_median_moves"].values()]
        if a_explains or b2b_leaves:
            b2["verdict"] = "EXPLAINS"
        elif not b2c_ok:
            b2["verdict"] = "INDETERMINATE"
            b2["failing_leg"] = ("B2-c machinery check: a globally "
                                 "permuted, multiset-preserving "
                                 "resample did not rise above the band "
                                 "on every replicate, so the battery's "
                                 "machinery did not demonstrate it can "
                                 "see a length/order effect")
        elif void_streams:
            b2["verdict"] = "INDETERMINATE"
            b2["failing_leg"] = ("B2-a " + ", ".join(void_streams) +
                                 ": no prefix consumable by all four "
                                 "compositions")
        elif all(mv < GAP for mv in all_moves) and not b2b_leaves:
            b2["verdict"] = "DOES NOT EXPLAIN"
        else:
            b2["verdict"] = "INDETERMINATE"
            b2["failing_leg"] = ("B2-a: a composition move at or "
                                 "above the excursion gap occurred "
                                 "without the registered directional "
                                 "band placement")
        say(f"B2 verdict: {b2['verdict']}")
    out["legs"]["B2"] = b2

    # ================= B3 — genre (site leg) ==============================
    say("B3: genre battery (site leg; object-type leg INDETERMINATE "
        "in advance, design §3 B3)")
    strata = m.b_strata(ind_seqs, ind_sites)
    b3 = {"object_type_leg": "INDETERMINATE (filed in advance, "
                              "design §3 B3)",
          "strata": {}}
    excursioning = []
    for label in sorted(strata, key=str):
        sq = strata[label]
        a3_obs = m.family_a_stats(sq)["A3"]
        v0 = len(m.counts_of(sq))
        lens = [len(q) for q in sq]
        band_a3 = []
        for i in range(1, n + 1):
            csq, _s, _info = m.build_profile_corpus(
                f"s115-adj-b3-{label}-{i}", v0, lens)
            band_a3.append(m.family_a_stats(csq)["A3"])
        exc = a3_obs > max(band_a3)
        if exc:
            excursioning.append(label)
        b3["strata"][label] = {
            "texts": len(sq), "tokens": sum(lens), "V0": v0,
            "A3": a3_obs, "band": [min(band_a3), max(band_a3)],
            "band_A3": band_a3, "excursions": exc}
        say(f"  {label}: A3 {a3_obs:.4f} vs band "
            f"[{min(band_a3):.4f}, {max(band_a3):.4f}] "
            f"excursions={exc}")
    minus_each = {}
    for label in excursioning:
        rest = [q for q, s in zip(ind_seqs, ind_sites) if s != label]
        minus_each[label] = m.family_a_stats(rest)["A3"]
    minus_all = None
    if excursioning:
        rest = [q for q, s in zip(ind_seqs, ind_sites)
                if s not in set(excursioning)]
        minus_all = m.family_a_stats(rest)["A3"]
    b3["excursioning"] = excursioning
    b3["pooled_minus_each_excursioning"] = minus_each
    b3["pooled_minus_all_excursioning"] = minus_all
    if registered:
        if len(strata) < 2:
            b3["verdict"] = "INDETERMINATE"
            b3["failing_leg"] = "stratum floors (fewer than two " \
                                "scoreable strata)"
        elif excursioning and len(excursioning) < len(strata) \
                and minus_all is not None and minus_all <= BAND_MAX:
            b3["verdict"] = "EXPLAINS"
        elif len(excursioning) == len(strata):
            b3["verdict"] = "DOES NOT EXPLAIN"
            b3["pattern"] = "uniform: every scoreable stratum " \
                            "excursions against its own band"
        elif not excursioning:
            b3["verdict"] = "DOES NOT EXPLAIN"
            b3["pattern"] = "aggregation anomaly (named per design " \
                            "§3 B3): no scoreable stratum excursions " \
                            "while the pooled corpus excursions"
        else:
            b3["verdict"] = "INDETERMINATE"
            b3["failing_leg"] = ("B3 attribution: the excursion "
                                 "pattern is mixed but removing the "
                                 "excursioning strata does not bring "
                                 "pooled A3 to or below the filed "
                                 "band maximum")
        say(f"B3 verdict: {b3['verdict']}")
    out["legs"]["B3"] = b3

    # ================= B4 — editorial construction ========================
    say("B4: editorial-construction battery (V-GROUP INDETERMINATE "
        "in advance, design §3 B4)")
    b4 = {"V-GROUP": "INDETERMINATE (filed in advance, design §3 B4)"}
    v_rev = m.family_a_stats([q[::-1] for q in ind_seqs])["A3"]
    b4["V-REV"] = {"A3": v_rev}
    say(f"  V-REV: A3 {v_rev:.4f}")
    raw_res = json.load(open(os.path.join(
        CUSTODY, "spec105/indus-reserve.json")))
    res_seqs = []
    for art in raw_res:
        for line in art["lines"]:
            flat = [s for g in line for s in g]
            if flat:
                res_seqs.append(flat)
    full = ind_seqs + res_seqs
    v_full = m.family_a_stats(full)["A3"]
    b4["V-FULL"] = {"A3": v_full, "sequences": len(full),
                    "tokens": sum(len(q) for q in full)}
    say(f"  V-FULL: A3 {v_full:.4f} over {len(full)} seqs / "
        f"{sum(len(q) for q in full)} tokens")
    idx = list(range(len(ind_seqs)))
    random.Random(VORD_SEED).shuffle(idx)
    perm_seqs = [ind_seqs[i] for i in idx]
    def bigram_counter(sqs):
        bc = Counter()
        for q in sqs:
            for x, y in zip(q, q[1:]):
                bc[(x, y)] += 1
        return bc
    counters_identical = (
        m.counts_of(perm_seqs) == m.counts_of(ind_seqs)
        and bigram_counter(perm_seqs) == bigram_counter(ind_seqs))
    a3_perm = m.family_a_stats(perm_seqs)["A3"]
    b4["V-ORD"] = {"seed": VORD_SEED, "A3_permuted": a3_perm,
                   "deviation": abs(a3_perm - FILED_A3),
                   "counters_identical": counters_identical,
                   "pass": counters_identical
                   and abs(a3_perm - FILED_A3) <= MACHINERY_TOL,
                   "construction_note": (
                       "Pooled A3 is a function of the pooled "
                       "unigram and bigram counters, which are "
                       "integer counts and exactly order-invariant "
                       "(verified identical). The frozen function's "
                       "floating-point entropy sums accumulate in "
                       "counter insertion order, so its value on a "
                       "permuted sequence list can differ from the "
                       "filed value in the last ulps; the leg is "
                       "therefore read at the design's own §1 "
                       "machinery-identity tolerance (1e-12), with "
                       "the measured deviation filed.")}
    say(f"  V-ORD: counters identical={counters_identical}, "
        f"A3 permuted {a3_perm!r}, deviation "
        f"{abs(a3_perm - FILED_A3):.2e}, pass={b4['V-ORD']['pass']}")
    if registered:
        if not b4["V-ORD"]["pass"]:
            b4["verdict"] = "INDETERMINATE"
            b4["failing_leg"] = "V-ORD (machinery)"
        elif BAND_MIN <= v_rev <= BAND_MAX \
                or BAND_MIN <= v_full <= BAND_MAX:
            b4["verdict"] = "EXPLAINS"
        elif v_rev > BAND_MAX and v_full > BAND_MAX:
            b4["verdict"] = "DOES NOT EXPLAIN"
        else:
            b4["verdict"] = "INDETERMINATE"
            b4["failing_leg"] = ("a constructible variant's A3 "
                                 "fell outside the rule's clauses "
                                 "(below the band minimum)")
        say(f"B4 verdict: {b4['verdict']}")
    out["legs"]["B4"] = b4

    # ================= §5 decision rule ===================================
    if registered:
        verdicts = {b: out["legs"][b]["verdict"]
                    for b in ("B1", "B2", "B3", "B4")}
        names = {"B1": "observation-unit mismatch",
                 "B2": "length under matched multiset",
                 "B3": "genre concentration",
                 "B4": "editorial construction"}
        explaining = [b for b, v in verdicts.items() if v == "EXPLAINS"]
        indet = [b for b, v in verdicts.items()
                 if v == "INDETERMINATE"]
        if explaining and not indet:
            row, outcome = 1, "EXPLAINED BY [" + ", ".join(
                names[b] for b in explaining) + "]"
        elif explaining and indet:
            row, outcome = 2, "EXPLAINED BY [" + ", ".join(
                names[b] for b in explaining) + "]"
        elif indet:
            row, outcome = 3, "NOT ADJUDICABLE AT THIS POWER"
        else:
            row, outcome = 4, ("CANDIDATE NOT EXPLAINED BY THE "
                               "REGISTERED ALTERNATIVES")
        out["decision_rule"] = {
            "row": row, "outcome": outcome, "battery_verdicts": verdicts,
            "explaining": [names[b] for b in explaining],
            "indeterminate_batteries": indet,
            "sub_leg_scope_filings": [
                "B3 object-type leg: INDETERMINATE in advance "
                "(no object-type variation in the source data)",
                "B4 V-GROUP leg: INDETERMINATE in advance "
                "(the source file records no grouping)",
                "B1-a and B1-c carry the inventory caveat "
                "(26 and 31 realized types against the Indus 372); "
                "only B1-b is inventory-matched"],
            "failing_legs": {b: out["legs"][b].get("failing_leg")
                             for b in indet}}
        say(f"§5 row {row}: {outcome}")
    out["run"] = "COMPLETE"
    return finish(0)


if __name__ == "__main__":
    sys.exit(main())
