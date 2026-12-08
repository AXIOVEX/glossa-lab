# Spec 127 — Execution outcome (2026-12-07)

The registered study was executed once, on
tower-compute, exactly as registered in spec.md, by
`records/execution-2026-12-07.py` over the pinned
custody objects. The full machine record is
`records/execution-results-2026-12-07.json` (96,805
bytes); TC-127-05 re-executes the filed script and
reproduces that file byte-for-byte (PASS). No claim
was intaken by this landing; no standing moves.

## Population and vectors

All three pins verified before anything was built
(KC-1): corpus `1e91e3a0…bc4`, lexicon `1215f194…4055`,
texts-full.csv `b731c7dd…7389`. The freeze rule over
the pinned lexicon reproduces exactly the 40 anchors.
The freeze-v2 population re-derives exactly: 368
distinct texts, 335 development / 33 held out,
development strata funerary 223, royal/temple 41,
document 42, graffito 22, other 7. Context vectors
were built for the 335 development texts only, under
§3's frozen rules (find-context distribution over the
population: other named site 239, temple precinct 56,
burial ground 37, unstated 3; object type unstated for
155 texts, ostracon 41, altar 34, stela 24, offering
table 22, graffito 18, and the remaining carriers
below that; material carried for 5 texts, wood). The
internal split gives fit 157 / score 178. No held-out,
reserve, or sealed text entered any vector, fit, or
score population (KC-2 not triggered).

## Conformance preflight — PASS (TH-1)

Class profiles (find-context class, object type,
material; the stratum never a feature) were fitted on
the fit subset and frozen before scoring — filed hash
`68afaa0724b68e878e434b1244ce0477eed6466f5856770255d4fb1b9aa835a7`.
Over the 174 score-subset texts of the four classes at
or above TH-2's floor (funerary, royal/temple,
document, graffito; the other stratum's 7 texts
excluded as registered), genre recovery accuracy is
**0.9598**, against a majority-class baseline of
0.7126 and a label-permutation null (B = 999, seed
12701) with mean 0.5323 and 99th percentile 0.5977:
Δ = **0.4275** over the null mean. The preflight
passes TH-1 by a wide margin. The channel recovers
independently known genre from context features alone:
context of record (site class, carrier, material)
carries the genre signal the REM record codes.

## Scoring run — FAIL (TH-4), filed as a design finding

Expected field profiles were fitted on the fit subset
only and frozen before any score-subset anchor profile
was computed — filed hash
`0c916a2c9aa3064c33cb278addb2502875db1861715786b5b07ff65d288c7f7c`
(rule S held; KC-3 not triggered). Of the 40 anchors,
**27 are eligible** under TH-3; 13 are ineligible with
causes on the face of the results file: l- not
probe-decidable; apedemk, bedewe, ked, kisri, mkdi,
mẖe, nbr, qoreti, tedḫe unattested in the score
subset; kdite, ktke, tolkte attested in fewer than 2
score-subset texts.

Recoveries: **2 of 27** — **wos** (gods, margin
+0.0023) and **sorey** (gods, margin +0.0018), the two
theonyms whose attested contexts are dominated by
temple and royal settings. The anchor-label
permutation null (B = 999, seed 12702) has mean count
3.068 and 99th percentile 7; the recovery rate
0.0741 sits **below** the null mean rate 0.1136
(Δ = −0.0396). Both TH-4 conditions fail. Under KC-5
this is filed as a finding about the channel and the
information available, and the bar is not moved:

**Finding.** At the registered granularity — four
context families over the whole development corpus —
context profiles do not discriminate the gold
inventory's semantic fields beyond the label
permutation null, even though the same features
recover text genre almost exactly. Genre is a property
of the text's setting, which the record codes richly;
field membership is a property of the word, and the
attested contexts of most anchors are dominated by the
same funerary majority (223 of 335 texts), so their
profiles are near-identical mixtures. The two
recoveries are the exception that shows the mechanism:
anchors whose usage is concentrated in a minority
setting (theonyms in temple/royal contexts) do carry a
distinctive profile. Two design facts are filed with
the finding: the places field's expected profile rests
on only 5 fit-subset texts (its three anchors are
rarely attested), and most anchors' margins are within
±0.005 — the match surface is nearly flat at this
granularity. A revised design (finer context features,
e.g. site-level profiles; a field-support floor;
genre-conditioned profiles) is a new registration, not
an amendment to this one. Gap G-127-1 (seal/iconography
supply) stands as registered.

## Closure

The study closes with this landing: the preflight
passed and is the channel's conformance evidence of
record; the scoring outcome is the filed FAIL above;
no candidate set is proclaimed as anything further
(the full ranked sets with margins stand in the
results file as generator output); no standing,
verdict, anchor, or tally anywhere in the program is
moved by this execution.
