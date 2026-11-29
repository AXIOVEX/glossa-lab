# Meroitic Benchmark — Leg C Unsupervised-Cells Correction (Spec 097)

**Date: 2026-11-29. This record corrects one empirical
statement in the benchmark outcome record of 2026-11-20
(`records/meroitic-benchmark-outcome-record-2026-11-20.md`),
following the Co-scientist Round R finding R-M-12
(`records/paper-review-adjudication-2026-11-29-round-r.md`,
Section C), approved by the owner on 2026-11-28. The outcome
record is NOT edited; its Leg C verdict (DIVERGED) and every
other statement in it stand. The corrected statement below
governs citation from this record onward.**

## The defect

The outcome record's headline reads state: "Unseen-dictionary
P@10 across all valid runs: **{0.0, 1.19, 1.45, 1.72, 3.45}**
— 0.0 in the unsupervised cells; the non-zero values are the
seeded cells, at chance level (1–3 pairs of 58–84)."

The attribution is wrong. Round R reconciled the original
and repair run indexes (`leg-c-runs.jsonl`,
`leg-c-runs-repair.jsonl`) into 72 distinct valid runs,
excluding the 18 superseded cells, and found 7 of the 24
valid unsupervised runs nonzero, each 1/84 = 1.19 percent:

- Arm 1, dimension 120, seed 1337;
- Arm 2, dimension 20, seed 2025;
- Arm 2, dimension 100, seeds 42, 1337, 2025;
- Arm 2, dimension 120, seeds 1337, 2025.

## The statement, re-issued

Unseen-dictionary P@10 across all valid runs takes the values
{0.0, 1.19, 1.45, 1.72, 3.45}, the non-zero values at chance
level. Small non-zero unseen results occur in both the seeded
and the unsupervised settings: in the unsupervised cells, 7
of 24 valid runs scored 1.19 percent (one correct pair in
84) and the rest scored 0.0. The paper's fixed point of
exactly 0 percent is not met in either setting, which is what
the outcome record's verdict already reports; no meaningful
unseen transfer follows from one correct pair, and the Leg C
verdict (DIVERGED — headline pattern reproduced, fixed points
not held) is unchanged.

## Application to the paper

The same correction is applied to the paper's section 3.3 in
the v5 revision package, with a correction note dated
29 November 2026 in the paper itself (v5 TeX SHA-256
`dd687ebd9af52b5817692f44b4d0da9fc53b3c9b6b7521dd711b5b81f6a1f571`;
PDF SHA-256
`4ff1289db26fbe2df65c5c3a31d6fecb809be99905993ed4f5adde7c9c061cfb`;
16 pages; NOT deposited — v4 remains the deposited version).

**AI disclosure:** this record was compiled by an AI agent
(Muse, via Muse) at the direction of Tristen Pierson, per
constitution sec. VI. It corrects the one statement named
above and changes no verdict, standing, or tally.
