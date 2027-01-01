# Spec 136 — Battery C contingency check (2027-01-01)

The comparator expansion analysis (goal record
spec135-comparator-expansion-analysis-2027-01-01.md) was written
before Battery C landed and flagged three dependencies in its
section 6. Each is resolved here against the landed Battery C
verdicts (records/battery-c-results-2027-01-01.md in the Spec 135
package; PR #963, merge f130be09).

## Section 6.1 — Greek separation (RANKING CONSEQUENCE: APPLIES)

Condition as drafted: if the Greek profile separates cleanly from
all three program corpora under B1, the W2-1/W2-2 priorities
stand; if Greek does not separate, Linear B (W2-2) is promoted to
priority 1, a syllabic known-language control becoming the fastest
test of whether the instrument or the corpora are at fault.

Battery C verdicts (B1-style, bar 0.001111): Greek-Iliad vs Indus
SUPPORTED (distance 7.7685, p = 0.0010); vs Meroitic-dev
SUPPORTED (11.3436, p = 0.0010); vs Eteocypriot-dev NOT SUPPORTED
(p = 0.8322, observed distance at or below its null mean). Greek
therefore did NOT separate cleanly from all three program corpora.
The condition is NOT met and the promotion APPLIES: Linear B is
priority 1 in the registered ranking, Cypriot Syllabic Greek
priority 2.

Cause, stated on the Battery C record's face: the non-separation
is the 2-text Eteocypriot-dev pooling artefact recorded in
Battery B — every comparator failed to separate from
Eteocypriot-dev in the same way (Cuneiform p = 0.1908, Egyptian
p = 0.6354) — and is not a measured Greek-Eteocypriot resemblance.
The promotion is nonetheless applied as drafted: the contingency
was pre-registered against the verdicts, not against their
explanation, and the syllabic control is the instrument that
discriminates the two readings.

## Section 6.2 — Cuneiform genre mix (NO CONSEQUENCE DRAWN)

Battery C administered the admitted CDLI bulk undifferentiated by
design; no genre split was run, so no genre-dominance verdict
arises. No consequence is drawn either way, and W2-5's numeral
rule gains no genre rule from this check.

## Section 6.3 — Egyptian distances (NO RANKING CONSEQUENCE)

Per the binding design fact of 2026-12-04, Egyptian is a
contact/genre channel only. Its Battery C distances (vs Indus
6.1704, vs Meroitic-dev 10.5887, both SUPPORTED; vs
Eteocypriot-dev NOT SUPPORTED under the same pooling artefact)
carry no ranking consequence for this wave.
