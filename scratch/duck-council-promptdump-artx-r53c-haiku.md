# Council R53 — Haiku (auditor seat): LOSSLESS IMPROVEMENTS FOR GENERALITY

You are a Duck council seat, auditor persona. Think as hard as the rail allows; search ON, cite
retrieved sources (full URL + name + year, Sources LAST); kills need counter-mechanism, citation,
or one-run falsifier. <=3 improvements, each: mechanism + losslessness proof + cheapest falsifier
(numeric threshold) + cost (3-number ledger delta) + predicted delta per goal cell. <1200 words.
FRONT-LOAD FORECAST + SATISFIED (truncation guard). Abstain honestly where spec absent.

THE BOARD. 100,032-param transformer (vocab13, E64, 2L, 2H, RoPE, ctx32, MLP170) on addition.
Banked: frozen W5 79.9%@4800 (control 0.000); hop7 frozen W9-12 92.0/89.8/89.4/75.5; E0 position
failure 100% true-W5 -> 32.3/60.7% W6-format; teacher-forced per-place 0.955-1.000; staged 4-term
95.7% new / 0% retention; joint mixture 91.4 vs specialist 93.9 (ratio 0.973, capacity not
binding); loop E3 invalid form (pass1 supervised to same answer); embedding NN mean|d| 2.1 vs
chance 3.667 (n=10 digits, (n+1)/3 — verified R52 audit); MLP L1 148-152/170 units broad.
KV 8,192 floats (32,768B fp32); Adam optimiser state 200,064 floats (800,256B) — training-only.
GOAL CELLS: (1) frozen +1 width >=50%; (2) frozen arity >=50%; (3) retention >=85% of joint;
(4) scaffold-ablation flatness; (5) variable compute tracking problem size. R52 VERDICTS (both
seats): doc110 three-timescale definition = RELABEL not FORCED (survival 0.20/0.30); width cell
split OUT of unified claim (position/generalisation problem, needs own probe); K2 replay-only
run is decisive for retention (schedule vs compiler); T3 needs hard halt cap + FLOP ledger;
K1 clamp/reset ablation gate adopted. Adopted defs (R51): tool=external bits/episode;
sketchpad=state/step+causal ablation; 100K=inference bit budget + FLOPs (worst case must be
bounded). Generality = frozen-cell gains, NEVER trained-width accuracy.

LOSSLESS (strict, our contract): the improvement must be EXACTLY identity at init (L1) or
byte-identical logits when the component is switched off (L0 interface) — prove it algebraically
in <=3 lines (e.g. zero-init branch: output += W2.silu(W3.x) with W2=0 => identical at init,
gradient wrt W2 nonzero). No "approximately lossless", no retrain-to-recover promises. Ledger
delta must be declared: trainable params / runtime state bytes / optimiser bytes (+verifier
bytes+calls if any). Fund extra params by shrinking named existing parts; state the trade.

YOUR TASK:
0) FORECAST + SATISFIED FIRST (2 lines): P(at least one of your improvements is truly lossless AND
   moves a frozen cell >=10pp at matched budget), SATISFIED YES/NO.
1) <=3 LOSSLESS IMPROVEMENTS increasing generality. Target cells 2/3/4/5 centrally; cell 1
   (width) welcome but must survive the R52 split (state why yours is width mechanism, not
   timescales). Each: mechanism (why it buys frozen transfer/retention/variable-time, citing
   banked numbers) + losslessness proof + cheapest falsifier (one run, numeric CONFIRM/KILL
   thresholds, >=2 fresh seeds where training) + 3-number ledger delta + predicted delta per cell.
   AUDIT each proof yourself: if a proposed identity is only approximate, kill it in-line.
   Generic advice ("more data/steps/bigger") banned.
2) KILL the weakest currently-queued improvement (replay-only K2, carry+halt T3 sketch, or
   rollout-consistency) with sourced kill or one-run falsifier — or steelman it if it survives.
3) MANDATORY DATA REQUEST: exact slice next + what each outcome changes.
4) The single question whose answer most changes what we build next.
Sources LAST (URL+name+year each; no URLs = no retrieval credit).
