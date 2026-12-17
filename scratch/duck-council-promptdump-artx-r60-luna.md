FORECAST + SATISFIED first two lines. VERIFY block per claim or UNVERIFIED.

CONTEXT: user flagged hub arithmetic errors historically; doc124-126 load-bearing math was formalized in Lean 4 + Mathlib v4.9.0 (Audit.lean, 20 theorems, no sorry), kernel-checked on GH run 50153131384 (duck-harness lean-audit.yml, conclusion: success). Your job: JUDGE statement fidelity — does each theorem as stated actually prove the doc claim at the strength prose asserts? Kernel soundness is Lean's; fidelity is yours.

STATEMENTS (exact):
A1 param_count: 13*64+64+13*64+2*(64+192*64+64*64+64+170*64+170*64+64*170)=100032.
A2 kv_bytes: 2*2*48*64*4=49152. A3 macs_per_layer: 192*64 + 64*64 + 170*64 + 170*64 + 64*170 = 49024.
A4 afters_sum: 98/100+99/100+76/100+100/100+78/100=451/100. A5 haiku_dropped_term: without 100/100 term =351/100. A6 finals_sum: 79/100+385/1000+31/100+31/100+135/1000=193/100. A7 giq_ratio: (193/100)/(451/100)=193/451. A8 giq_value_bounds: 85/1000 < 193/451/5 < 86/1000.
A9 dose_means: (109+946+1157)/1000/3=553/750; (113+237+109)/1000/3=153/1000; diff=1753/3000. A10 dose_diff_bounds: 584/1000 < 1753/3000 < 585/1000.
A11 joint_mean: (1+998/1000+982/1000+999/1000+997/1000)/5=622/625. A12 joint_mean_ge: 92/100 ≤ 622/625.
A13 bootstrap_halfwidth: (1272/10000-531/10000)/2=741/20000 ∧ 3/100<741/20000 ∧ ¬(741/20000<1/100).
A14 ordered_resamples: 5^5=3125. A15 unordered_resamples: C(9,5)=126.
B1 rope_dot (over R, cos/sin Real): pair-dot(q,x;k,y) = (e1e2+o1o2)cos(x-y)+(e1o2-o1e2)sin(x-y). B2 depends_only_on_diff corollary. B3 rope_norm: rotation preserves pair norm.
C1 masked_sum_truncation (Q): causally-masked weighted sum over range N = over range(i+1) for i<N. C2 weights-only (softmax denominator) corollary.

JUDGE QUESTIONS: (1) B1→full attention score: sum over 16 pairs — any gap? (2) C1/C2→two-block transformer padded≡truncated: what induction (layers/positions, RMSNorm+MLP locality) is NOT in Lean, and does doc126 §2/§3 overclaim by omitting it? (3) Any A-statement weaker than prose (bounds vs point quotes)? (4) NOT Lean-covered by design: bootstrap Monte Carlo itself, JS↔torch parity (empirical), attention-map readings — flag any doc prose implying Lean covers these.

End: SATISFIED + open questions. No retrieval credit without URLs.
