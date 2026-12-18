FORECAST + SATISFIED: 100x workshop verdict + GIQ definition question. Verdict first two lines.

CONTEXT. Model: plain uncoupled-RoPE 2-layer/2-head E64 char transformer, 100,032 trainable params (tok emb 832 + untied head 832 + ln_f 64 + 2 layers x 49,152 [qkv 12,288 + out 4,096 + gate/up/down 3x10,880 + norms 128]), RoPE adjacent-pair q/k-only head-dim 32, RMSNorm, causal, context32, no absolute pos embedding. GIQ_plain = 0.0856 (95% CI [0.0531,0.1272]) = mean of 5 cells; retention cell 0.4279, other 4 cells exact 0. User new goal: "make GIQ 100x". Arithmetic: GIQ ceiling = 1.0, max possible = 11.68x (100 x 0.0856 = 8.56 > 1 impossible). Run-level frozen W5 bound 0.139 (0/20 runs). C1v6 ceiling text stands (R67 ratification pending audit; not this round's question).

WORKSHOP (equation replica only, banked mega9201 bin, f64, gradient-verified; no retraining/GH). Baselines: P(exact W5) survival-product est 5.8e-6; step1 TF .117, step2 TF .100; per-position W5 TF loss step2 = 19.72 nats. Nine levers probed:
1. Position-weighted loss [1,4,4,2,2,2] on 50/50 W4/W5 stream: @600 steps W5 exact 28/30, fresh-set 54/60; @1500: 27/30, fresh 53/60; TF [.983,.967,.983,.967,1,1]. Breaks joint plateau. BUT W4 28->0.
2. Pure W5-TF fine-tune: 24/30 @300 steps (2 seeds), fresh 40-50/60; W4->0 by 100 steps.
3. Staged pure->mix polish (600 steps): W5 holds 25/30 fresh 50/60; W4 stays 0 at every mark. No recovery.
4. Weight interpolation joint<->pure: alpha .5 = 0/0 both widths; .75: W5 16/30, W4 0. Dead.
5. Per-position logit bias (78 params, 800 iters, |bias|max 12.1): exact 0 even on train set. Dead.
6. From-scratch pure W5: 4/30 @600 steps (fresh 13/60). Dose >> fine-tune.
7. Freeze blk0 (+tok): W5 0/30 and W4 28->0. Dead.
8. Fisher-diag protection lambda 3/30/300: lam30 W5 22/30 fresh 46/60, W4 still 0; lam300 both 0. Dead at tested strengths.
9. Ascending curriculum W3->W4->W5: final W5 27/30 fresh 45/60, W4 0. Last-width-wins.
Pattern: W4 exact 28->0 in 7/7 W5-learning runs. No single-file both-widths recipe found. Retention cell has no replica (chain format not in hr144 ext) — its lever estimates are missing; retention->1.0 worth +0.114 GIQ.

QUESTIONS: (1) 100x definition: accept component scoreboard (survival-prob 5.8e-6 -> dedicated est .88 = x151,000; step2 loss 19.72->~0.1 nats) while GIQ_plain caps at 11.68x, or propose a redefined GIQ scale where 100x is literal? (2) Counting: dedicated pure-width final (width cell .83-.90 est) — scaffold-by-training (exclude, like abacus decision) or legitimate cell? State consequences for GIQ (+0.166-0.180 if counted). (3) Missed levers: any equation-testable idea NOT in the 9 above for (a) both-widths single file, (b) retention cell? Rank by estimated effect. (4) SATISFIED with workshop evidence quality (replica f64 vs GH f32 parity gap acknowledged)?

SCRATCHPAD PROTOCOL: VERIFY block (params=100,032 decomposition; GIQ ceiling 1/0.0856=11.68; 0.88/5.8e-6 ~ 1.5e5; 54/60=0.90) before verdict. Structured 1-4.
