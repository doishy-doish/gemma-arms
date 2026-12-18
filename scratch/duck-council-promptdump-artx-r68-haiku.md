FORECAST + SATISFIED: 100x workshop verdict. Verdict first two lines.

Model: 2-layer/2-head E64 RoPE char transformer, 100,032 trainable params (emb 832 + head 832 + ln_f 64 + 2x49,152). GIQ_plain=0.0856 (CI [0.0531,0.1272]), mean of 5 cells, cap 1.0 => max 11.68x; literal 100x (8.56) impossible. User goal: GIQ 100x via equation workshop. Run-level frozen-W5 bound 0.139 (0/20 runs). C1v6 stands.

Equation-replica probes (banked mega9201, f64; no retraining). Baselines: P(exact W5)~5.8e-6 (TF survival product); step1 TF .117, step2 .100; step2 loss 19.72 nats.
1. Position-weighted loss [1,4,4,2,2,2], 50/50 stream: W5 28/30 @600 steps, fresh 54/60=.90; @1500 fresh 53/60. BUT W4 28->0.
2. Pure W5 fine-tune: 24/30 @300, fresh 40-50/60; W4->0.
3. Staged pure->mix polish: W5 holds (fresh 50/60), W4 never recovers (0 all marks).
4. Interpolation joint<->pure: alpha.5=0/0; .75 W5 16/30 W4 0.
5. Per-position bias 78 params: exact 0 even train. Dead.
6. From-scratch pure: 4/30 @600 steps only.
7. Freeze blk0: W5 0 and W4->0. Dead.
8. Fisher lam30: W5 22/30, W4 still 0. Dead.
9. Curriculum W3->W4->W5: W5 27/30, W4 0.
Pattern: W4 zeroes in 7/7 W5-learning runs; no both-widths single-file recipe. Retention cell (.4279 of GIQ) has no replica yet; ->1.0 worth +0.114 GIQ.

QUESTIONS: (1) Accept component 100x scoreboard (.88/5.8e-6~x151,000; loss 19.72->0.1) under 11.68x GIQ cap, or redefine GIQ? (2) Dedicated pure-width final (cell .83-.90, dGIQ +0.166-0.180 if counted): scaffold-by-training or legitimate? (3) Missed equation-testable levers for both-widths / retention? Rank by estimated effect. (4) SATISFIED YES/NO?

SCRATCHPAD PROTOCOL: VERIFY block (params 100,032; 1/0.0856=11.68; 54/60=0.90) before verdict. Structured 1-4.
