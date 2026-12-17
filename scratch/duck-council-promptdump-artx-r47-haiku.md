# Council R47 — final micro-round: addressing the three R46 blockers exactly

You are one seat (Luna or Haiku; identical text sent to both, isolated first forecasts) of the HALT-R external council. Oss excluded. Claim cites must be numbers or text in this brief; no repo access assumed. Answer with: closure re-vote per item, MANIFOLD complete yes/no, and SATISFIED-YES or SATISFIED-NO with any remaining blocker named as a falsifiable claim.

## R46 votes (verbatim substance)

Luna: all items CLOSED, MANIFOLD COMPLETE, SATISFIED-YES.
Haiku: SATISFIED-NO on exactly three points; everything else CLOSED:
1. S6 OPEN: split-gate adopted after results; caveat must be attached to each gate-dependent banked number (s53 falsifier unrun does not block by itself).
2. A2 OPEN: commit date is client-set; need server-side record showing R41 thresholds existed before held-out dispatch (run 49983954892, 2026-12-17T05:28:36Z).
3. MANIFOLD NOT COMPLETE: M2, M3, M10, M11, M15 unaccounted — threshold them or declare out of scope explicitly.

## Fix 1 — S6: caveat attached per gate-dependent number

Every banked number whose interpretation depends on the post-hoc split gate (GateA binary chain / GateB capabilities, adopted R41 after results) is listed here, each tagged [POST-HOC SPLIT-GATE CAVEAT]:
- Ternary from hop7 bin ≤17.5% (HR099): counted GateB-negative, not goal failure, ONLY under the post-hoc gate. [POST-HOC SPLIT-GATE CAVEAT]
- 4-term frozen = 0 (HR096/HR099): GateB-negative ONLY under the post-hoc gate. [POST-HOC SPLIT-GATE CAVEAT]
- Subtraction unstarted (M8 pilot designed, vocab has no '-'): excluded from GateA ONLY under the post-hoc gate. [POST-HOC SPLIT-GATE CAVEAT]
- Binary chain W9T 96.5/85.8 (ctx32), W12T 91.4, W15T 91.3 (ctx48): "complete to ctx ceiling" ONLY under the post-hoc gate. [POST-HOC SPLIT-GATE CAVEAT]
- Gate forecasts (GateA 5-20%, GateB 1-5%): gate-relative by construction. [POST-HOC SPLIT-GATE CAVEAT]
Falsifier M12 (s53 per-hop ≥90% within 4 hops/153,600 draws; PASS restores hybrid goal) remains unrun by design in the manifold. The caveat is permanent: no gate-dependent PASS may be quoted without it.

## Fix 2 — A2: SERVER-SIDE ordering evidence (GitHub Actions timestamps, not client dates)

- R41 dispatch pair runs on gemma-arms (server-side created_at): 49983222717 created 2026-12-17T05:23:09Z, updated/completed 05:24:26Z, conclusion success; 49983229544 created 05:23:12Z, completed 05:24:16Z, success. These runs produced the R41 replies containing the pre-registered A2 thresholds (hop5-W6 sig0 ≤50%; hop7-W8 sig0 ≥90%).
- Evidence commit e44633d1b9dc carrying the R41 Haiku reply: author/committer 05:24:11Z (client-set, corroboration only).
- Held-out dispatch run 49983954892 (duck-harness, HR100): created_at 2026-12-17T05:28:36Z — server-side Actions timestamp, fetched via API.
Ordering: R41 runs completed by 05:24:26Z (server-side) precede held-out dispatch 05:28:36Z (server-side) by 4m10s. Thresholds pre-date execution on server records, independent of any client clock. Held-out outcomes: hop5 W6 sig0 36.0/37.5% (≤50 PASS), hop7 W8 sig0 98.0/99.0% (≥90 PASS).

## Fix 3 — MANIFOLD accounting for M2, M3, M10, M11, M15

- M2 DONE: ctx48 hop8 frozen W10 = 94.7%, +1/+2 gap 1.8pp (PASS recorded).
- M3 DONE: skip12 seed53 replicate W12T = 84.1% (gap 7.3pp vs s31 91.4%, inside historical spread).
- M10 DONE: binary fresh abacus-trace cell exists, recorded 5.5-11.5% across seeds against Haiku R40 thresholds (≥50% pass / ≤5.5% fail): recorded as DONE-exists, FAIL-side range, no new claim added.
- M15 DONE (audit, 0 draws): receipts for S6/A1/A4/A5 banked numbers are in docs71-79 and registry HR093-HR099; cited in R42 briefs.
- M11 DECLARED OPTIONAL / OUT OF SCOPE for gating: paired-seed power analysis (8 seeds x2 arms) for future multi-seed claims. No banked claim depends on M11; the M5' decision rule uses 3 seeds with an INDETERMINATE band instead. Stated explicitly per your R46 condition.
Full manifold otherwise unchanged: M1 (FAIL-as-written recorded), M4, M5', M6, M7, M8, M12, M14, M16 (FAIL recorded) thresholded; M9, M13 DONE.

## CLOSURE RE-VOTE request

Re-vote S6, A2, and MANIFOLD completeness on the fixes above, and give final SATISFIED-YES/NO. If NO, name the remaining blocker as a falsifiable claim with a number attached. Forecasts if asked: GateA chain completion to ctx96 5-20%; M6 staged ternary ≥90% 3-15%; GateB any capability PASS 1-5%.
