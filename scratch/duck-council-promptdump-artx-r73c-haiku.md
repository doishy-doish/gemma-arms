# Council R73b — QK tradeoff, Lion death, sim/trust audit (HALT-R)

You are Haiku (reasoning=low, tools=true). SCRATCHPAD PROTOCOL: VERIFY block first (recompute quoted numbers; VERIFY PASS/FAIL each), FORECAST + SATISFIED at end. Stamp: promptdump-artx-r73c-haiku.

Context: tiny E64 transformer, 100,032 params (963 stale hint, ignore), traces T1 direct / T2 carry / T3 chains; stag = staggered RoPE anneal 600; NorMuon/Adam/Lion. Denominators own44 n30, fresh44 n60. Doc176 GH wave: predictions pre-registered before dispatch, scored after. Trust L1 needs 3+ consecutive hits in a band excl. trivial region.

Measured (doc176):
- QK-norm (weightless RMS q/k norm), T1 stag cold NorMuon warm 1500: noqk fresh {36,49,49} med49; qk fresh {43,44,49} med44, mean 45.3 vs 44.7. qk @1000 own {24,26,23} all ignited vs noqk {3,24,19}. step0: qk 1/30 vs noqk 28/30 (warm destroyed). joint+qk fresh {25,37} vs joint {46,45}. Pre-reg median-delta [0,+10] MISS, joint [45,55] MISS, ignition HIT.
- Lion (c=0.9m+0.1g sign, m=0.99m+0.01g; clipGrad norm<=1 before dispatch): lr 1e-3/3e-4/1e-4 x2 seeds = fresh 0/60, own 0/30, tf 1.47-1.89, 6/6 arms. Adam ctl: fresh {49,20}, tf {.09,.50}.
- Sim v3 (55 arms): LOO MAE 11.48 SD 13.57; qk +9.0, Lion -22.4, joint -0.46 (shrinkage; residual +16-20), jointXqk -6.2. F4 s9203 actual 49 vs 40-wide [29,54]. Trust L0 (0 qualifying; vacuous excluded).

Q1 QK: ignition winner, median loser, warm-destroyer, joint-harm. Single-format default? Joint off? Governing metric: ignition/median/mean? Falsifier + number (e.g. QK fresh-init).
Q2 LION: rank (i) sign-diffusion under low-SNR anneal-collapse grads, (ii) lr semantics (Adam same lr worked), (iii) clip x sign (positive rescale; sign-invariant except history weights), (iv) no adaptivity/polar. Predict Lion id-pos (no anneal) fresh44 under top mechanism + falsifier.
Q3 SIM/TRUST: re-forecast F1 joint3000, F2 jointT1T3, F3 jointFresh, F5 T2wd8@3000, F6 joint s9203 (doc175 corrected: 47/47/17/3/45; sim v3: 34.8/-/13.8/14.5/32.1). Is the 27-wide band too wide to earn L1? Does F4 [29,54] count? Revised criteria or defend.
Q4 S3 buffer reuse (per-thread pools, 73 dalloc sites, OMP; bit-identical, wall -10-25 pct): stale-read/alias risks? Extra gate (canary)? Wall plausible (polar dominates)?
Q5 Rank next: S3 buffer / marks-to-3000 (F1,F6) / Lion id-pos / QK fresh-init / MTP / Kronecker GN. Falsifier each.

FORECAST F1,F2,F3,F5,F6 + SATISFIED YES/NO: sim v3 + trust protocol decision-grade? VERIFY first.
