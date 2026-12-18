FORECAST + SATISFIED first line. Structured 1-4.

Context: TinyLM E64, 100,032 params. Exact f64 JS replica: 963 ms/step batch16 (polar 638 + backprop 325; 1500 steps ~24 min). Adopted: SIG positions + staggered per-pair homotopy + NorMuon exact polar (resid 7.8e-16). User suspects speedups are lossy; asks why JS not GitHub torch (f32, Adam-only, no SIG/NorMuon knobs).

Claims to attack:
C1 Worker-sharded per-item grads summed in FIXED order, one update = BIT-EXACT?
C2 Polar scratch-buffer reuse, same summation order = BIT-EXACT?
C3 Per-step trig table reusing same Math.cos/sin values = BIT-EXACT in-engine?
C4 Analytic forward-over-reverse HVP vs finite-difference (~0.7 s/HVP): exact + ~3x cheaper?
C5 torch f64 CPU BLAS + SVD polar: object-exact, rounding differs: acceptable oracle?
C6 Keep JS oracle, port stack to GH torch workhorse.

1. Holes in C1-C3 bit-exactness? (order, cloning, JIT/FMA, Math.cos ulp, -0/NaN) or CONFIRMED+conditions.
2. Rank paths by gain x risk x build cost. First pick?
3. Bit-exact vs object-exact: when is each required? JS oracle keep/replace?
4. SATISFIED YES/NO + corrections.

SCRATCHPAD PROTOCOL: VERIFY block (params 100,032 decomposition; 638+325=963; 1500x0.963~24min) before verdicts.
