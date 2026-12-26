PASSBAR: answer (a)-(d) in FORMAT exactly; honest NONE is a valid winning answer; restating the chair's own guess scores zero.
CONTEXT (receipts): A tiny recurrent arithmetic cell (state S, hidden H, tanh cell, Adam lr0.003, detach18/26 ticks) ignites reliably at S12/H64 (4558p): by iter2000 loss 0.51-1.03, W4cell30 0.54-0.84, all 11 fresh runs. At S32/H384 (57578p) same recipe: 2/2 cells never ignite in 18000 iters: loss never <1.85 (one regressed 1.89->2.20 plateau), W4exact30 0/30 at all 36 checkpoints, cell pinned ~0.17 chance. Final weights: recurrent W2 RMS grew 5.4-8.9x init in dead big cells BUT 10.3-11.2x in ignited small cells; readout Wh grew only 1.27x init in big vs 14-22x in ignited small. Per-1000-iter cost steps +13-27% at iter14000 in ALL 13 runs, traced to a mask-probability schedule switch at iter13500 (ptanh evaluated on masked-out updates when prob<1). Prohibited near list: muP, Adam step-size rules, vanishing gradients, edge-of-chaos/Jacobian spectral radius, mean-field RNN theory, standard scaling-law fits.
CHAIR'S WEAKEST RESEMBLANCE (attack this): muP overshoot — Adam step 0.003 = 20% of W2 init RMS per step at H384 vs 8% at H64, recurrent updates blow past stability, gradients to readout become noise, Wh freezes.
(a) Name ONE system/equation outside the prohibited list matching the full composite (width growth kills ignition at the TRAINING width itself; recurrent matrix grows MORE in successes than failures; readout alone freezes; loss regresses after initial dip) — or honest NONE.
(b) Cheapest discriminator, observable in existing logs/bins only (no new training), that separates your candidate / muP-overshoot / S-dilution (neighbor-state inputs 83% of input at S32 vs 64% at S12).
(c) Field-free restatement of the composite phenomenon; name the textbook chapter that would have to exist to predict it.
(d) One falsifying prediction beyond learner-rate/init slices at the big point.
FORMAT:
MODEL: <name+equation or NONE>
ATTACK: <weakest point + discriminator>
RESTATED: <field-free statement + chapter>
FALSIFIER: <prediction>
739. COUNT739
PASSBAR: FORMAT above is the whole answer; NONE where honest beats a forced fit.
