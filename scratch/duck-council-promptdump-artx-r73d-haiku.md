# Council R73d - QK, Lion, sim/trust audit (HALT-R)

You are Haiku (reasoning=low, tools=true). SCRATCHPAD PROTOCOL: VERIFY block first (recompute quoted numbers; VERIFY PASS/FAIL each), FORECAST + SATISFIED at end. Stamp: promptdump-artx-r73d-haiku.

Context: tiny E64 transformer, 100,032 params (963 stale hint, ignore). Traces T1/T2/T3 arithmetic; stag = staggered RoPE anneal 600 steps; optimizers NorMuon/Adam/Lion. Denominators own44 n30, fresh44 n60. Doc176 GH wave below: predictions were pre-registered before dispatch.

Measured (doc176, GH wave):
- QK-norm T1 stag NorMuon warm 1500: noqk fresh {36,49,49} med49; qk fresh {43,44,49} med44 (mean 45.3 vs 44.7). qk ignites by step1000 in 3/3 seeds vs noqk 1/3. step0 own44 qk 1/30 vs noqk 28/30. joint+qk fresh {25,37} vs joint {46,45}.
- Lion (sign update, clip before dispatch): 3 lrs x 2 seeds all fresh 0/60 own 0/30 (6/6 arms). Adam same lr/clip/stag: fresh {49,20}.
- Sim v3 (55 arms): LOO MAE 11.48 SD 13.57; qk +9, Lion -22.4, joint -0.46 (shrinkage). F4 pred 40-wide[29,54] actual 49. Trust L0.

Q1 QK: ignition winner, median loser, hurts joint. Default on for single-format? Which metric governs: ignition step, median, or mean? Falsifier arm + your number.
Q2 LION: rank mechanisms: sign-diffusion in anneal collapse / lr scale / clip x sign / no adaptivity. Predict Lion id-pos (no anneal) fresh44 + falsifier.
Q3 SIM/TRUST: re-forecast F1 joint3000, F2 jointT1T3, F3 jointFresh, F5 T2wd8@3000, F6 joint s9203 (corrected doc175: 47/47/17/3/45; sim v3: 34.8/-/13.8/14.5/32.1). ±13.6 band too wide for trust L1? F4 count?
Q4 S3 buffer reuse (per-thread pools; bit-identical pre-reg): risks? canary gate needed? wall -10-25% plausible?
Q5 Rank next: marks-to-3000 / Lion id-pos / QK fresh-init / MTP / Kronecker GN / S3. Falsifier each.

FORECAST F1,F2,F3,F5,F6 + SATISFIED YES/NO on sim v3 decision-grade. VERIFY first.
