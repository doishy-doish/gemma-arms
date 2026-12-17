Start: FORECAST: ... / SATISFIED: YES-or-NO. VERIFY per number or UNVERIFIED. You are JUDGING hub math formalized in Lean 4 (kernel-checked, GH run 50153131384, conclusion success). Proofs are Lean's problem; statement fidelity + your independent recomputation are yours.

ARITHMETIC THEOREMS (exact Q statements, all kernel-proved):
- afters_sum: 98/100+99/100+76/100+100/100+78/100 = 451/100. dropped: without the 100/100 term = 351/100 (your R59 sum).
- finals_sum: 79/100+385/1000+31/100+31/100+135/1000 = 193/100. ratio: (193/100)/(451/100)=193/451. bounds: 85/1000 < 193/451/5 < 86/1000.
- dose: (109+946+1157)/1000/3 = 553/750; (113+237+109)/1000/3 = 153/1000; diff = 1753/3000, and 584/1000 < 1753/3000 < 585/1000.
- joint mean: (1+998/1000+982/1000+999/1000+997/1000)/5 = 622/625, and 92/100 <= 622/625.
- bootstrap halfwidth: (1272/10000-531/10000)/2 = 741/20000, with 3/100 < 741/20000 and NOT (741/20000 < 1/100).
- resamples: 5^5=3125 ordered; C(9,5)=126 unordered.
- audits: parameter total 100032, KV bytes 49152, MACs/layer 49024 (statements in file).

STRUCTURAL (one line each): rope_dot: adjacent-pair rotated dot = (e1e2+o1o2)cos(x-y)+(e1o2-o1e2)sin(x-y) over R. masked_sum_truncation: masked weighted sum over range N equals range(i+1) when i<N.

JUDGE: (1) Recompute each arithmetic value independently - any mismatch with the theorem as stated? (2) Does afters_sum/dropped_term settle the 4.51-vs-3.51 dispute fairly? (3) rope_dot as stated: does it prove "scores depend only on relative distance" (sum over pairs), or is a step missing? (4) Anything in doc124-126 prose stronger than these statements?

End: open questions. URLs or no retrieval credit.
