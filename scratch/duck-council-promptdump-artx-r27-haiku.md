# COUNCIL R27 (GENERATIVE) — break the TinyLM acquisition wall (HR-081 postmortem)
# Persona: EXPERIMENTALIST. Thinking ON, search ON. Sources list with full URLs for literature claims.
CONTEXT: 100,032-param character LM (vocab13, RoPE rev2, frozen parent SHA 8edc86a2aaff9b39f3922e84ba370edf0beafc98e4f7dd718c6842f83bf30b9c, ctx32). HR-081 HAS RUN (GH run 49840884264, 9/9 jobs, 600 Adam steps lr.001, 16 targets/step from this parent): arms unstrat-MSD / strat-MSD / strat-LSD-reversed, seeds 17/31/47, stream = HR-080 2282 addition rows operands 00-49. VERDICT KILL: primary contrast arm3-arm2 exact = 0.0000pp, CI [0,0]. Primary = 1200 unordered clusters / 4764 oriented, operands 00-99 with max>=50, pair-disjoint from train+evals.
POSTMORTEM WALLS (receipts hr081-postmortem.json, all 9 cells):
W1 FORMAT COLLAPSE: predicted hundreds digit = '0' on 2620/2620 required-hundreds items in EVERY arm; ~100% correct when hundreds not required. Train sums <=98, so pad3 hundreds token is constant '0' in all training targets.
W2 RANGE NOVELTY: operand tens digits 5-9 never appear in operand position in lineage training (00-49 only). Rest stratum (sum<100) gold tens are exclusively 5-9; model predicts 8/9 in 4/2144 items; tens accuracy there 0.2%; hwReq tens 9-12%.
W3 RESOLVED: parent orientation asymmetry (0/300 vs 300/300) is GONE - high-left ~= high-right units ~11% in all arms.
W4 DOSE/SEED INSTABILITY: full train-stream exact: strat mean 11.47%, lsd mean 11.98%, but lsd seed17 = 4.91% vs siblings 15.5%. Units on primary ~10-11% (chance) everywhere; train units 10-26%.
W5 JOINT: exact = product of three per-digit failures; fixing any one digit alone still yields ~0 exact.
LITERATURE RECEIPTS: Lee et al. 2307.03381 (formatting changes + data scale -> sharp phase transitions; CoT-style stepwise data big gains from scratch). Kazemnejad et al. 2305.19466 (NoPE beats RoPE/ALiBi/APE for length generalization; scratchpad format highly sensitive). Tiny-transformer scratchpad study 2610.09003 (division scratchpad + hierarchical curriculum 4.0%->86.7%; padding gradient-starvation artifact; pretraining prerequisite). Shattered compositionality 2601.22510 (skills acquired reverse/parallel order, correlational matching not causal composition; warns human-order curricula). STaR 2203.14465 (positive-only verified bootstrap needs non-floor base).
CANDIDATES TO RANK:
C1 DOSE: 2400-6000 steps, same HR-081 arms/format (Lee phase-transition bet).
C2 FORMAT FIX: drop pad3 (variable-length answer, no constant hundreds token) or emit hundreds-carry only when present; single-variable vs strat-MSD.
C3 RANGE-COMPLETE: train operands 00-99 (all digits in operand positions), test fresh PAIR-disjoint same-range pairs (removes W2 confound; changes question from range-extrapolation to pair-generalization).
C4 B1 CARRY-TOKEN SCRATCHPAD: LSD-order per-digit (carry-out,digit) pairs then answer; on range-complete data.
C5 PHASE0-COMPLETE (T1+T6): LSD + stratified + 20% anchor rehearsal (HR-081 arms had anchorFrac=0 - the synthesized Phase 0 never actually ran).
C6 POSITION ABLATION: NoPE or abacus-style place-value-aligned positions replacing RoPE.
C7 HR-082 SCALE: 1M-param (E144/L4/H4) cells vs 100K retrained, preregistered 2x2 (trainer built+smoked).
TASK: 1) Rank C1-C7 for THIS model/parent/budget with mechanism reasons tied to W1-W5 (say explicitly which wall each candidate does/does not break). 2) Up to 2 MISSING mechanisms. 3) ONE concrete next staged prereg (call it HR-083): exact arms, stream range, target format, steps, primary-set definition, milestone numbers. 4) FORECAST: exact-match on YOUR primary at YOUR budget + P(clear fresh-exact >=20% acquisition gate). <900 words, reasoning first. Sources list with full URLs.
