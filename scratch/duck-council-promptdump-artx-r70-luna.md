FORECAST + SATISFIED first line. Structured 1-4 below.

CONTEXT: TinyLM E64, 100,032 params (832 tok + 832 head + 64 ln_f + 2 blocks x (128 ln + 12,288 qkv + 4,096 out + 10,880 gate + 10,880 up + 10,880 down)... verify arithmetic yourself). Exact f64 JS replica (hand-derived backprop) runs 963 ms/step at batch 16 = polar 638 ms + backprop 325 ms (1500 steps ~24 min). Adopted stack: SIG positions via per-pair staggered homotopy + NorMuon (converged cubic exact polar, resid 7.8e-16). User suspects proposed speedups are lossy shortcuts and asks why JS at all when GitHub (torch CPU trainer, f32, Adam-only, no SIG/NorMuon knobs) is available. Attack or confirm each claim.

CLAIMS TO FALSIFY:
C1 Worker-sharded microbatch gradients (8 workers, per-item fwd+bwd) summed centrally in FIXED item order, one update: claimed BIT-EXACT vs serial.
C2 Scratch-buffer reuse in polar matmuls, identical summation order: claimed BIT-EXACT.
C3 Per-step RoPE trig table (same Math.cos/sin values reused across items/layers): claimed BIT-EXACT within one JS engine.
C4 Analytic forward-over-reverse HVP vs finite-difference HVP (measured FD ~0.7 s/HVP batch16): claimed exact object, ~3x cheaper.
C5 torch/JAX f64 CPU + BLAS polar via SVD: object-exact in reals, rounding differs from JS replica: claimed acceptable oracle substitute (10-100x faster).
C6 Keep JS replica as oracle + port stack to GH torch as workhorse: claimed best split.

QUESTIONS:
1. For C1-C3: any hole in bit-exactness (arrival-order summation, structured-clone rounding, Math.cos cross-engine ulp variance, JIT/FMA contraction in JS, -0/NaN, worker scheduling)? Concrete failure scenario or CONFIRMED with conditions.
2. Rank C1-C6 speed paths by gain x exactness-risk x build cost. Which single path first?
3. JS oracle vs GH torch: when is bit-exact actually required vs object-exact sufficient? Keep both, replace, or merge? Criteria.
4. SATISFIED: are the losslessness classifications above correct as stated? YES/NO + corrections.

SCRATCHPAD PROTOCOL: VERIFY block first (param decomposition; 638+325=963; 1500x0.963s=1444s~24min; quintic-vs-exact relFro 0.218 if used) before verdicts. Numbers you cannot verify: mark UNVERIFIED.
