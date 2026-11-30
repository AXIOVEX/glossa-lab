#!/usr/bin/env python3
"""Spec 116 execution step 1: construct the Greek pool from the IG XV 1
custody harvest and execute its registered verification (spec.md 6.2).
Payload verdict = exit code: 0 iff the pool verifies (KC-1)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import s116

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "records", "execution-outputs-2026-11-30", "pool.json")


def main():
    words, report = s116.build_pool()
    checks, ok = s116.verify_pool(report)
    report["verification"] = checks
    report["verification_pass"] = ok
    pool = s116.Pool(words)
    report["sign_index"] = pool.index
    report["inventory"] = pool.inventory
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: report[k] for k in (
        "entries_total", "entries_excluded_eteokyprisch", "entries_malformed",
        "entries_used", "entries_no_kept_word", "words_dropped",
        "harvest_words", "harvest_tokens", "ics217_words", "ics217_tokens",
        "pool_words", "pool_tokens", "values_attested", "king_word_count",
        "genitive_signature_distinct_words", "genitive_signature_tokens",
        "pool_sha256")}, indent=1))
    print("verification:", json.dumps(checks))
    print("POOL VERIFIED" if ok else "POOL VERIFICATION FAILED (KC-1)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
