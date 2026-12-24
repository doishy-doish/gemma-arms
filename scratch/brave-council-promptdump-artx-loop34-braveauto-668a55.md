PASSBAR
You are a council seat (loop34 HALT-R). Loop33 (blinded): W7-col0-survival rule scored e-set 3/3 for all predictors; luna gradMax conjunct 8/8 fitted; gptoss gate rule self-falsified. Both rules are FITTED on the same 8 bins — consistency, not held-out validation. Your loop32/33 functional-probe BUILDs converged (luna continuation-robustness R, haiku noise-invariance). R is now defined and UNMEASURED on every bin: your R predictions are genuinely held-out. Reply ONLY in the format at the end.
=== R-PROBE DEFINITION (frozen doc619) ===
Widths W7/W8/W9, T5 items seed2026 n=60. Perturbations: P1 swap operands (gold trace identical); P2 operand-a thousands digit +1 mod10; P3 operand-b thousands digit +1 mod10 (P2/P3 preserve col0 gold). Score = TF col0 exact under perturbed prompt. R_W = fraction exact over 60 items x 3 perturbations. Bands: high >=0.6, mid (0.4,0.6), low <=0.4.
=== BIN CLASSES (known outcomes, doc618) ===
Plateau (W8 col0 alive): e14 (W8=53), h14 (39), f14 (60), h13 (58). Collapse (W8 dead): e11 (6), e13 (13), h12 (4). Exception: h11 (W7 alive 55 but W8=2).
Chair frozen: plateau R8 high, collapse+h11 R8 low, P(full separation)=0.55. Luna conjunct rule frozen verbatim for future fresh bins: alive iff W7 col0>=50 AND gradMax>3.0.
=== TASK ===
PRED1: R8 band (high/mid/low) for each bin: e14 h14 f14 h13 e11 e13 h12 h11. PRED2: your probability that full separation holds (every plateau R8 > every collapse+h11 R8). PRED3: R7 band for h11 (high/mid/low) — does the exception bin look plateau at W7 under perturbation? BUILD: if R separation fails, name the next functional property (re-roll a dead block: sibling/ignition/gate-tail/bitsW7/W7-rule into functional form); if R holds, name the R-refinement (which perturbation carries the signal). KILLED: loop33 parts you concede (incl. gptoss gate rule, pure-W7-alone if you reject it, fitted-rule-as-validation).
FORMAT:
MODEL: name-or-DEAD
PRED1: e14, h14, f14, h13, e11, e13, h12, h11 bands
PRED2: probability full separation 0..1
PRED3: h11 R7 band + probability
BUILD: next property or refinement max 600 chars
KILLED: parts conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: kill condition max 300 chars
739. COUNT739
PASSBAR
