# Council R72 — intelligence drivers + simulator audit (HALT-R)

You are Haiku (reasoning=low, tools=true). SCRATCHPAD PROTOCOL: VERIFY block first (recompute quoted numbers; VERIFY PASS/FAIL each), FORECAST + SATISFIED at end. Stamp: promptdump-artx-r72-haiku.

Context: tiny transformer E64, 100,032 params (963-token hint obsolete—ignore), arithmetic traces T1 direct / T2 carry-explicit / T3 chains; stag = staggered RoPE homotopy anneal 600 steps; NorMuon polar optimizer. Denominators own44 n=30, fresh44 n=60. Single-seed finals chaotic; marks = dose-to-criterion. GH wave follow-up results below are measured receipts.

Measured (doc172/173):
- Warm-started Jacobi polar: stag arms 0/30 own + 0/60 fresh, 11/11 arms. Cold polar: T1 stag s9201 18/11/29, s9202 25/26/54 (own44/own55/fresh44). id-pos fine either way. Cold = default now.
- Joint multi-teacher T1+T2+T3, one optimizer step, cold: fresh46 + fresh45 (seeds 9201/9202), ignites @1000 steps. Single-T1 fresh: 29 / 54 (unstable).
- Your R71 digit-8x probe (T2): TF loss 0.82→0.59, 0.60→0.30; greedy exact 0/60, 3/60. Weighting rejected.
- tern60 = 0/60 in every stag arm (anneal eats retention).

Simulator: ridge trained on 24 pre-doc172 arms: in-sample MAE 8.5/60, held-out 19 arms MAE 15.1 (warm-stag pred 25-31 actual 0; joint pred-as-single actual 45-46). Corrected v2 (43 arms): LOO MAE 11.2, SD ±13.7. Futures pred: F1 joint3000=36, F2 jointT1T3=32, F3 joint-fresh=15, F4 T1stag s9203=30, F5 T2wd8@3000=15, F6 joint s9203=32.

Q1: Which ONE math tool next: (a) feature-ridge scaling law, (b) dose-response trajectory/ignition-step model, (c) quadratic/GN local model (doc165 HVP bands: indefinite −90..+24)? Pick one, give estimable form + data bill.
Q2: Rank by expected dose-to-criterion gain: joint@3000, joint-T1T3, joint-fresh, EMA soft teacher, snapshot retention teacher, multi-op trunk, frontier sampling. Falsifier number each.
Q3: Correct F1-F6 predictions with your numbers. Most-likely-wrong?
Q4: Missing intelligence driver in our list (cold polar, anneal recovery, joint stability, dose, fresh-death, sig-death, T2 wall)?

FORECAST F1-F6 + SATISFIED YES/NO: is v2 simulator decision-grade for choosing next arms? VERIFY first.
