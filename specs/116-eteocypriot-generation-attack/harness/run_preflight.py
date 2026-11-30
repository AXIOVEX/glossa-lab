#!/usr/bin/env python3
"""Spec 116 conformance preflight driver (execution 2026-11-30).

Runs every executable cell (1-13) over 20 true controls (replicates 0-19)
and 20 false-positive controls (replicates 20-39) at exactly the frozen
corpus's size (11 sequences, 54 tokens), plus the cross-family hallucination
guard over the 20 planted isolate controls of cell 1. All registered
constants, control constructions, searches and accuracies live in s116.py;
this driver only schedules units and files raw outputs.

Each (cell, replicate, kind) is one work unit in a worker process. Raw
per-cell results land in records/execution-outputs-2026-11-30/cell-NN.json
(guard: guard.json); timestamped progress lines naming cells completed of
13 and units completed of total go to preflight-progress.log in the same
directory. Payload exit code 0 iff every unit completed without exception.
"""
import json
import os
import sys
import time
import traceback
from multiprocessing import Pool as MPPool

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s116
from s116 import Pool as CorpusPool

OUT = os.path.join(os.path.dirname(HERE), "records",
                   "execution-outputs-2026-11-30")
WORKERS = 16

_POOL = None


def _init():
    global _POOL
    words, _rep = s116.build_pool()
    _POOL = CorpusPool(words)


def _lm_for(pool, rec):
    if rec.get("lm_window") is not None:
        return s116.window_lm(pool, rec["lm_window"][0], rec["lm_window"][1])
    return s116.full_pool_lm(pool)


def _top(cands):
    return max(cands, key=lambda c: c["fit"])


def _run_family(pool, rec, rng):
    cell = rec["cell"]
    segs = rec["segments"]
    lm = _lm_for(pool, rec)
    if cell in (2, 3, 4):
        return s116.run_f2(segs, lm, rng, pool, rec.get("boundaries"))
    return s116.run_f3(segs, lm, rng, pool)


def run_unit(unit):
    cell, rep, kind = unit
    pool = _POOL
    t0 = time.time()
    try:
        if kind == "guard":
            rec = s116.gen_true_control(pool, 1, rep)
            segs = rec["segments"]
            lm = s116.full_pool_lm(pool)
            rng = s116.random.Random(rec["gen_seed"] + 700000)
            f2 = s116.run_f2(segs, lm, rng, pool, None)
            f3 = s116.run_f3(segs, lm, rng, pool)
            frm = s116.search_frm(segs, rng)
            mix = s116.mix_screen(segs, lm, pool)
            flags = s116.not_screen(segs)
            out = {"cell": "guard", "rep": rep, "gen_seed": rec["gen_seed"],
                   "f2_top_fit": round(_top(f2)["fit"], 4),
                   "f2_top_scheme": _top(f2)["scheme"],
                   "f3_top_fit": round(_top(f3)["fit"], 4),
                   "f3_top_scheme": _top(f3)["scheme"],
                   "frm_statistic": round(frm["fit"], 4),
                   "frm_ratio": round(frm["ratio"], 4),
                   "mix_share_greek": round(
                       sum(1 for a, _m in mix if a) / len(mix), 4),
                   "not_flagged": len(flags)}
            return ("guard", out, time.time() - t0)

        if kind == "true":
            rec = s116.gen_true_control(pool, cell, rep)
        else:
            trec = s116.gen_true_control(pool, cell, rep - 20)
            rec = s116.gen_fp_control(pool, cell, rep, trec)
        segs = rec["segments"]
        truth = rec["truth"]
        base = {"cell": cell, "rep": rep, "kind": kind,
                "gen_seed": rec["gen_seed"],
                "fp_kind": rec.get("kind") if kind == "fp" else None}

        if cell in (2, 3, 4, 5, 6, 7, 8, 9, 10):
            rng = s116.random.Random(rec["gen_seed"] + 700000)
            cands = _run_family(pool, rec, rng)
            top = _top(cands)
            out = dict(base)
            out["candidates"] = {
                c["scheme"]: {"fit": round(c["fit"], 4), "k": c["k"],
                              "proposals": c["proposals"],
                              **({"accuracy": round(
                                  s116.candidate_accuracy(c, truth), 4)}
                                 if kind == "true" else {})}
                for c in cands}
            out["top_scheme"] = top["scheme"]
            out["top_fit"] = round(top["fit"], 4)
            if kind == "true":
                out["true_scheme"] = truth.get("scheme") or truth.get("convention")
                out["top_accuracy"] = round(
                    s116.candidate_accuracy(top, truth), 4)
                out["top_transform"] = top["transform"]
                out["top_decoded"] = [[pool.sign(t) for t in seg]
                                      for seg in top["decoded"]]
            return (str(cell), out, time.time() - t0)

        if cell == 1:
            rng = s116.random.Random(rec["gen_seed"] + 700000)
            best = s116.search_f1(segs, rng)
            out = dict(base)
            out.update({"fit": round(best["fit"], 4),
                        "boundaries": best["boundaries"],
                        "ending_inventory": best["ending_inventory"],
                        "proposals": best["proposals"]})
            if kind == "true":
                out["boundary_f1"] = round(s116.boundary_f1(
                    best["boundaries"], truth["planted_boundaries"]), 4)
                out["segmentation"] = [
                    [[pool.sign(t) for t in m] for m in seg]
                    for seg in best["segmentation"]]
            return ("1", out, time.time() - t0)

        if cell == 11:
            rng = s116.random.Random(rec["gen_seed"] + 700000)
            best = s116.search_frm(segs, rng)
            out = dict(base)
            out.update({"statistic": round(best["fit"], 4),
                        "ratio": round(best["ratio"], 4),
                        "groups": best["groups"],
                        "slot_positions": best["slot_positions"],
                        "proposals": best["proposals"]})
            if kind == "true":
                out["slot_f1"] = round(s116.boundary_f1(
                    best["slot_positions"], truth["slot_positions"]), 4)
            return ("11", out, time.time() - t0)

        if cell == 12:
            lm = _lm_for(pool, rec)
            scr = s116.mix_screen(segs, lm, pool)
            out = dict(base)
            out["attributed_greek"] = [bool(a) for a, _m in scr]
            out["margins"] = [round(m, 4) for _a, m in scr]
            if kind == "true":
                labels = truth["labels"]
                out["labels"] = labels
                out["accuracy"] = round(sum(
                    1 for (a, _m), lab in zip(scr, labels)
                    if a == (lab == "greek")) / len(labels), 4)
            else:
                out["share_greek"] = round(
                    sum(1 for a, _m in scr if a) / len(scr), 4)
            return ("12", out, time.time() - t0)

        if cell == 13:
            flags = s116.not_screen(segs)
            out = dict(base)
            out["flags"] = flags
            out["n_flagged"] = len(flags)
            if kind == "true":
                tally = set(truth["tally_indices"])
                hit = len(tally & set(flags))
                out["score"] = 1.0 if hit == 2 else (0.5 if hit == 1 else 0.0)
            return ("13", out, time.time() - t0)

        raise ValueError(f"unhandled unit {unit}")
    except Exception:
        return ("error", {"unit": list(unit),
                          "traceback": traceback.format_exc()},
                time.time() - t0)


def main():
    os.makedirs(OUT, exist_ok=True)
    words, report = s116.build_pool()
    checks, ok = s116.verify_pool(report)
    assert ok, checks
    units = []
    for cell in range(1, 14):
        for rep in range(20):
            units.append((cell, rep, "true"))
        for rep in range(20, 40):
            units.append((cell, rep, "fp"))
    for rep in range(20):
        units.append((1, rep, "guard"))
    total = len(units)
    log_path = os.path.join(OUT, "preflight-progress.log")
    done_cells = set()
    cell_units_done = {}
    per_cell = {}
    errors = []
    t_start = time.time()

    def log(msg):
        line = f"{time.strftime('%Y-%m-%dT%H:%M:%S%z')} {msg}"
        with open(log_path, "a") as fh:
            fh.write(line + "\n")
        print(line, flush=True)

    log(f"preflight start: {total} units, {WORKERS} workers")
    with MPPool(WORKERS, initializer=_init) as mp:
        for key, out, dur in mp.imap_unordered(run_unit, units, chunksize=1):
            if key == "error":
                errors.append(out)
                log(f"UNIT ERROR {out['unit']}")
                continue
            per_cell.setdefault(key, []).append(out)
            cell_units_done[key] = cell_units_done.get(key, 0) + 1
            expected = 20 if key == "guard" else 40
            if cell_units_done[key] == expected and key not in done_cells:
                done_cells.add(key)
                path = os.path.join(
                    OUT, "guard.json" if key == "guard"
                    else f"cell-{int(key):02d}.json")
                rows = sorted(per_cell[key],
                              key=lambda r: (r.get("kind", ""), r["rep"]))
                with open(path, "w") as fh:
                    json.dump(rows, fh, indent=1, sort_keys=True, default=str)
                n_cells = len([k for k in done_cells if k != "guard"])
                log(f"cells completed {n_cells}/13 "
                    f"(guard {'done' if 'guard' in done_cells else 'pending'}): "
                    f"cell {key} written ({expected} units)")
            n_done = sum(cell_units_done.values())
            if n_done % 20 == 0:
                log(f"units completed {n_done}/{total} "
                    f"({time.time() - t_start:.0f}s elapsed)")
    if errors:
        with open(os.path.join(OUT, "preflight-errors.json"), "w") as fh:
            json.dump(errors, fh, indent=1)
    n_done = sum(cell_units_done.values())
    log(f"preflight done: {n_done}/{total} units, {len(errors)} errors, "
        f"{time.time() - t_start:.0f}s wall")
    with open(os.path.join(OUT, "preflight-summary.json"), "w") as fh:
        json.dump({"units_total": total, "units_done": n_done,
                   "errors": len(errors),
                   "wall_seconds": round(time.time() - t_start, 1),
                   "workers": WORKERS}, fh, indent=1)
    return 0 if (n_done == total and not errors) else 1


if __name__ == "__main__":
    sys.exit(main())
