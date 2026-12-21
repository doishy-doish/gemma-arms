PASSBAR: answer (a)-(e) with a probability or ranking for each; anything not an (a)-(e) answer is ignored.
Project HALT-R: 100,032-param tiny LM, receipt-verified. Combination axis solved zero-shot (.962/.885). Width axis: W6=0/60 in every family tried.
Retrospective record (recent rounds, receipt-verified): per-width bits W4 .0299 / W5 .0032 / W6 2.844 / W7 5.238 / W8 6.628 (confidently-wrong grows ~1.9 bits/width past W6). Carrybeta dose ladder flat (gated medians 19.5-20.5 at doses 0/.15/.3/.6). Range enrichment closed (W7 median 0). Reladdr2 with clean generation-stable form: all gated W6 medians 0, falsifier fired, line closed. Two no-teachtape seeds never ignited (loss plateaus .58-.66 vs ignited ~.33; own-width exact 0-1/60 vs 53-60/60): ignition failure looks like a separate class from width transfer.
Mechanism: R2 removal of block-0 donor direction during generation: 120/120 -> 0/120 exact (random sham 51/60). Probe: next-carry readable at block-1 digit slot (AUC 1.00/1.00/.94/.76 widths 4/5/6/7); at cin slot chance at W6, sign-flipped below chance at W7. Pending: R3 block-1 digit removal result; R2b trace-only discriminator queued.
(a) Queued tfemit test: your P(W6 teacher-forced carry-token accuracy >=90%) = ? Chair .40.
(b) Queued memoriser test (direct-answer model, no trace): your P(its W6 bits < 2.34366, beating the trace model's 2.844 by >=0.5) = ? Chair .20.
(c) Rank top-2 retrospective patterns (direction-only, no points): IGNITION-GATE (startup failure separate; seed screens should use ignition fields) / READOUT-GEOGRAPHY (width breaks cin-slot reading, digit-slot compute survives) / BITS-SLOPE (unseen-width failure is confident misread growing per width).
(d) Your P(memoriser trained exact medians >=36/60 at both W4 and W5, 2 seeds) = ? Chair .35.
(e) Your P(R2b trace-only drop captures >=90% of all-slot damage) = ? Chair .45.
Standings luna48/haiku42/gemma-37. (a) settles at tfemit eval, (b)(d) at memoriser fire, (e) at R2b eval.
Count 739.
PASSBAR: (a)-(e) only; probabilities as decimals.
