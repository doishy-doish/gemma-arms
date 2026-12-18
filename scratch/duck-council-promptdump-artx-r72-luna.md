# Council R72 — what increases intelligence? Simulator audit + hypothesis ranking (HALT-R tiny-LM)

You are Luna (reasoning=low, tools=true). SCRATCHPAD PROTOCOL: VERIFY block first (recompute any quoted number you rely on; state VERIFY PASS/FAIL per item), then FORECAST + SATISFIED verdict at end. Stamp: promptdump-artx-r72-luna.

## Context (all measured, GH lanes, E64 hidden=64, 100,032 params, 963 = aparams? no: 963 is token-budget hint from prior rounds — ignore if irrelevant; params stay 100,032)

Model: 2-layer transformer, E64, vocab 13, trained on arithmetic traces. Formats: T1 direct MSD, T2 carry-explicit digitwise, T3 carry-in-chains. Positions: id / sig / stag (staggered RoPE homotopy anneal over 600 steps). Optimizers: Adam, NorMuon (polar). Doses 1500 steps bs16 ≈ 22-60s/arm on GH runners. Denominators: own44 n=30, fresh44 n=60, seed9201/9202; single-seed 1500-step finals are chaotic (NorMuon), dose-to-criterion marks are the robust readout.

## New measured results (doc172/173, GH wave — "GH wave" follow-up)

- Warm-started Jacobi polar (v9 speed change, per-step tolerance-lossless to ~1e-13): stag arms 0/30 own, 0/60 fresh in 11/11 arms incl. controls. Cold polar (v3-style): T1 stag s9201 own18/55:11/fresh29, s9202 own25/55:26/fresh54. id-pos unaffected either way. Cold now default.
- Joint multi-teacher (T1+T2+T3 items mixed per batch, ONE optimizer step, cold): s9201 own21/55:23/fresh46, s9202 own23/55:22/fresh45 — seed-stable, ignites by step1000; single-T1 ranges fresh29-54 across seeds. T2 format inside joint: 0/60.
- T2 digit-loss ×8: TF loss 0.82→0.59 / 0.60→0.30, greedy exact ~0/60. Weighting hypothesis rejected; representational account (attention locked to prev-newline at failing digit columns, doc169) stands.

## Simulator built this turn (ridge, target fresh44/60)

Trained ONLY on pre-doc172 24-arm C wave (cold polar era): in-sample MAE 8.5/60. Held-out doc172/173 arms (19): MAE 15.1. Error anatomy: warm-stag predicted 25-31 actual 0 (missing interaction); joint predicted as single (25-31) actual 45-46 (missing +~18 effect); T2 predicted 9-15 actual 0. Corrected v2 (43 arms, +polarWarm, +warm×stag, +joint, +wd8 features): LOO MAE 11.2, LOO SD ±13.7. Weights: warm×stag −19.3 combined, armT2 −18.3, posSig −19.3, initFresh −17.1, joint +2.3 (ridge-shrunk; v1-residual implies +16-20 — instability at n=43).

Pre-registered futures (v2 pred ±13.7): F1 joint3000 cold: 36. F2 joint-T1T3 1500: 32. F3 joint FRESH 1500: 15. F4 T1 stag cold s9203: 30. F5 T2wd8 3000: 15 (suspect too high). F6 joint s9203: 32.

## Questions

Q1 MATH TOOL: pick ONE next simulator: (a) feature-ridge scaling law (current), (b) per-format dose-response trajectory model (marks 300-1500, ignition-step estimand), (c) quadratic/Gauss-Newton local model around warm weights (your R69 sysID lineage; doc151 exact HVP bands measured: indefinite, lambda −90..+24), (d) something else specified estimably. State: estimable form, parameters vs n arms needed, compute bill, what it predicts that others cannot.
Q2 RANK intelligence hypotheses by expected dose-to-criterion gain: joint@3000, joint-T1T3-only, joint fresh-init, EMA soft self-teacher (alpha .3), snapshot retention teacher (tern=0 in all stag arms), multi-op trunk (+/−/compare), frontier loss-guided sampling, homotopy-order permutations. Give rank + one falsifier number each.
Q3 CHALLENGE futures F1-F6: correct any prediction with your own number + reasoning. Which is most likely wrong and why?
Q4 AUDIT driver list: cold≫warm polar under stag; stag anneal collapse→recover; dose 1500→3000 gains (banked T1 fresh44 44→54 python wave); fresh-init death @1500; static-sig death from warm; joint stability; T2 representational wall. What driver is missing from this list given the registry evidence?

FORECAST each of F1-F6 (your numbers), then SATISFIED YES/NO on whether the corrected simulator is decision-grade for choosing next arms. VERIFY block first. No new training proposed without falsifier.
