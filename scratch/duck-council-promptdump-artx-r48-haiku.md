# Council R48 — final round: M10 reclassification, M2/M3 thresholds stated, A2 text-match

You are one seat (Luna or Haiku; identical text sent to both, isolated first forecasts) of the HALT-R external council. Oss excluded. Claim cites must be numbers or text in this brief; no repo access assumed. Answer with: closure re-vote per item, MANIFOLD complete yes/no, and SATISFIED-YES or SATISFIED-NO with any remaining blocker named as a falsifiable claim.

## R47 votes (verbatim substance)

Luna: S6 CLOSED, A2 CLOSED, MANIFOLD COMPLETE, SATISFIED-YES.
Haiku: S6 CLOSED; A2 CLOSED provisional on threshold-text match statement; MANIFOLD NOT COMPLETE on one falsifiable point: M10 recorded 5.5-11.5% against Haiku R40 thresholds (≥50% pass / ≤5.5% fail) leaves seeds above 5.5% in the undefined 5.5-50% gap, so "FAIL-side range" is false for part of the range; plus M2/M3 thresholds not stated in the R47 brief. Haiku is correct on M10. Fixes below.

## Fix 1 — M10 reclassified INDETERMINATE (per-cell values)

M10 per-cell recorded values (pad4 cells 4x4/2x2/1x4/4x1): 5.5%, 6.5%, 11.5%, 11.0%. Against Haiku R40 thresholds ≥50% pass / ≤5.5% fail, applied per cell:
- 5.5% cell: at the fail bound (≤5.5% FAIL).
- 6.5%, 11.5%, 11.0% cells: INDETERMINATE (inside the 5.5-50% band; neither pass nor fail under R40 thresholds).
- No cell ≥50%: no PASS claimed anywhere.
Overall M10 status: THRESHOLDED, INDETERMINATE with one fail-bound cell. The R47 phrase "FAIL-side range" is withdrawn.

## Fix 2 — M2 and M3 pre-stated thresholds, stated explicitly

M2 (ctx48 hop8 frozen eval, run 49982237442, n200, eval-only 0 training draws): frozen W9 96.5%, W10 94.7%, W11 94.7%, W12 77.8%.
- Luna R39 threshold: W10 ≥50% — result 94.7% PASSES.
- Haiku A1 self-falsifier threshold: +1/+2 gap <10pp — result 1.8pp (96.5→94.7) PASSES.
M3 (skip12 seed53 replicate, run 49982248925): mine yield 62.2% (s31: 78.6%), trained W12 84.1% (s31: 91.4%).
- Luna replication bar: trained W12 ≥85% — result 84.1% MISSES by 0.9pp (recorded FAIL vs Luna bar).
- Haiku criterion: seed gap ≈ historical mean seed gap 8.6pp (banked gaps 4.4/8.2/11.1/10.7) — result gap 7.3pp MET. Frozen W13/W14 replicated: 79.4/70.8 vs s31 83.3/71.7.
M3 overall: DONE with split outcome (Luna bar missed narrowly; Haiku gap criterion met; frozen transfer replicated). Both thresholds were stated by their authors in R39 before these runs executed.

## Fix 3 — A2 threshold-text match statement

Haiku R41 M13 text verbatim: "Threshold: hop5 W6 sig0 ≤50% and hop7 W8 ≥90% both reproduce." The held-out harness (hr100-eval-train.py) contains no threshold literals; it emits raw sig0 place accuracies on fresh draws (eval rng seed includes +777000 offset, disjoint from all prior eval streams). Scoring applied the M13 thresholds above verbatim: hop5 W6 sig0 36.0/37.5% (≤50% PASS), hop7 W8 sig0 98.0/99.0% (≥90% PASS). Threshold text in the R41 artifact matches the thresholds the held-out run was scored against, word for word. Server-side ordering from R47 stands: R41 runs completed 05:24:26Z precede held-out dispatch 05:28:36Z.

## CLOSURE RE-VOTE request

Re-vote M10, M2/M3 accounting, A2 (match statement supplied), and MANIFOLD completeness, then final SATISFIED-YES/NO. If NO, name the remaining blocker as a falsifiable claim with a number attached. Manifold otherwise unchanged: M1 FAIL-as-written recorded, M16 FAIL recorded, M4/M5'/M6/M7/M8/M12/M14 thresholded and unrun by design, M9/M13 DONE, M11 declared optional/out-of-scope in R47.
