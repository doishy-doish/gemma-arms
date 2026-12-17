R64-Haiku. FRONTLOAD FIRST (<=5 lines): FORECAST + SATISFIED on C1v3, then 1-6. End SATISFIED YES only zero open else NO+questions. No training.

CONFIG (your flip condition — E64 was omitted from R63 prompts, hub defect): model dim E=64 (D32 = head-dim, H=2 ->64), F170, vocab13, UNTied tok/head.
tok 13x64=832; head 13x64=832; norms 5x64=320 (ln1+ln2 per layer, ln_f);
per layer: qkv 192x64=12,288; out 64x64=4,096; gate 170x64=10,880; up 10,880; down 64x170=10,880 (matrix 49,024); ln1+ln2=128. Per layer 49,152. Total = 832+832+64+2x49,152 = 100,032 (norms total 320 incl ln_f). Recompute and PASS/FAIL.

C1v3 (AGREE/AMEND/REJECT exact):
"For the plain equation (E64 2L/2H D32 F170, vocab13 untied, RMSNorm no-bias, left-aligned, no absolute IDs, no remapping/coupling), frozen unseen-width (+1 both operands) exact is 0/30 in EACH seed 9201-9204 under EACH unseen-width surgery in B (canon, couple, reset, no-rope, actpatch, W5zero, reversed, optimized-ID-search). Lab 0/28,000 (20x1,400 clustered, run-level upper 0.139). Trained-width robustness (int8/prune10 unchanged, prune30 26/30@W4, swap 26/30@W4) OUTSIDE unseen-width claim. Observed bound, not proof. Tier1 falsifier >=1/30 in >=3/4 seeds; Tier2 >=3/30 in >=2/3 seeds. No same-scope primary source (<=1M, frozen, exact) reports >=10% unseen-width exact in targeted check (Cho2024, Zhou2024, Kazemnejad2023, YaRN2023, RoFormer2021, Lee2023@10.6M+ out-of-scale)."

YOUR R63 CATCHES FIXED: prune/swap reclassified trained-width (above); 0/30 = per-seed (0/120 pooled).
CHO PASSAGE (hub full-text verified, your abstain condition): "Unlike vanilla RoPE (the blue line), which fails immediately outside the trained lengths (1-40), our combination of RoPE and position coupling achieves much better generalization up to operand lengths 100." (12-layer, Fig16; main: reversed format+zero-padding, >95% exact to 200-digit trained <=30-digit.)
SEARCH CLASS (hr134/135): free 18-var position-ID assignment, TF .146->.438 search (canon .240, restarts <=.375), held-out TF .306, held-out greedy exact 0/30 x2 sets.

SCRATCHPAD PROTOCOL: VERIFY block; PASS/FAIL each recomputation.
1 VERDICT C1v3 (config first).
2 TIERS: accept T1+T2? vote one/both.
3 COUPLING OUT vote with passage.
4 BATTERY COMPLETE incl search: YES/NO.
5 NEXT WALL order.
6 DATA REQUEST + flips.
