# COUNCIL R18 — prompt-dump audit + make TinyLM think-refine-act work
# Persona for YOU this round: MECHANIST (integer-arithmetic/mechanistic sketches: block sizes, bit-widths, error bounds vs 0.02 tolerance, acceptance thresholds with agreement rates at stated n).
# Thinking ON, search ON. End with a Sources list: every <citation src=N> mapped to full URL + paper + year. No URLs = no retrieval credit.

## THE WORLD (complete; do not ask for other files)

MODEL: 100,032-param character LM, vocab 13 (newline,+,0-9,=), RoPE rev2 (NO learned absolute positions), parent SHA 8edc86a2aaff9b39f3922e84ba370edf0beafc98e4f7dd718c6842f83bf30b9c. Frozen parent for all finetunes.

BANKED RECEIPTS (recomputed this round from JSON primaries):
- ADDITION in-domain is the bottleneck: R1 child train exact 222/2282 (9.73%). R5 comparison-trained children: train addition 427-480/2282 exact; per-digit correct: hundreds 2282/2282, tens ~1830/2282, units ~490-538/2282 (units = worst slice in-domain).
- COMPARISON: R1 OOD 149/400; 40 invalid outputs, ALL equal left operand tens digit, ALL left-40-49 slice. Parent = constant baseline 200/400 (never trained on comparison).
- HR-077 error-selected verifier feedback vs UNSTRATIFIED random (band 60-69 final): start 502/600, feedback 536, random 582; paired 0 vs 46 discordant, delta -7.67pp. CONFOUND: random not orientation-matched.
- HR-078 stratified random (matched per high-value x orientation), final 80-89: start 422, feedback 551, random 572; paired -3.5pp (4 vs 25 discordant, 571 ties).
- HR-079 post-hoc band 90-99 (chosen AFTER seeing 80-89): parent 300/600 (0/300 when high operand LEFT, 300/300 when high RIGHT), R3-start 410, feedback 572 (27 invalid), random 544 (52 invalid); invalids all = left tens digit on high-left cases. No paired discordants banked. Exploratory.
- HR-080 trace supervision (5 digit/carry fields then answer, 600 steps, matched token budget): syntax valid 218/218 in-domain + 1200/1200 OOD; complete traces exact 8/218 in-domain, 0/1200 OOD. Format learned, arithmetic not.
- THINKACT original (direct/guided/selfplay/hybrid x seeds 17/31/47, 600 updates): dev at floor (best 4/512 orientations).
- THINKACT corrected followup (GH, frozen final, 512 fresh upper2 pairs, pair-both-orientations primary): corrected minus direct = -0.0032552, 95% CI [-0.0065104, -0.0006510] -> KILL for that bundled self-play package. Length-4 exact = 0/512 all arms. Verifier-assisted (system) seed47: both arms 0.0068.
- Target accounting: 16 target positions/update, 9600/seed, 28800/arm. Context 8 in HR lane, 32 in ThinkAct lane; do not pool across lanes.

LITERATURE (primaries checked): Lee et al. 2307.03381 Teaching Arithmetic to Small Transformers: plain MSD-first plateaus, reversed (LSD-first) output "significantly enhances performance" + improves sample complexity; scratchpad formats also tested, from-scratch small transformers. Cho et al. 2405.20671 position coupling (architecture change). Zhou et al. 2310.16028 RASP-L conjecture. McLeish et al. 2405.17399 Abacus embeddings (architecture change). Zelikman et al. 2203.14465 STaR: finetune on verified-correct self-generated rationales beats direct finetune — BUT requires non-floor base rationale ability.

## CANDIDATE DESIGNS TO JUDGE (single-variable each, frozen parent, 600 steps unless stated)

A. HR-081 REVERSAL: direct-MSD (control) vs LSD-first reversed answer arm; ONLY the answer order changes. Seeds 17/31/47. Primary: fresh in-domain exact (00-49 pairs disjoint from train). Secondary: upper2 pair-both, length4. Gate: reversal must beat direct in-domain first.
B. DOSE: direct arm 600 vs 2400 steps, all else frozen. Tests whether prior kills are undertraining artifacts.
C. ORIENTATION: direct arm with orientation-stratified sampling (equal high-left/high-right exposure), all else frozen.

## YOUR TASK (Mechanist doctrine)
1. CRITIC: steelman ONE rival candidate (A or B) in 2-3 sentences; KILL one candidate (or one claim above) with an arithmetic/mechanistic kill: show the numbers (block/context fit at ctx32 for reversed targets, token accounting, error bound vs 0.02) or a one-run falsifier.
2. IMPROVE: give ONE improved merge/design with falsifier + cost (GH CPU-minutes) + predicted delta vs bar, with an acceptance threshold stated as agreement rate at a stated n (e.g. parity max-logit error <=2e-4 style gates).
3. COMMIT: state unconditionally what result flips your vote on A.
4. SATISFACTION: YES only if zero open questions — else NO + enumerate exact open questions.
5. MINI-FORECAST: predicted in-domain exact band for arm A (reversed) at 600 steps, P(A passes its gate), and the single delta that changes the forecast most.
<1200 words. Free-text reasoning FIRST (>=2 sentences), vote/commit last. Sources list at end with full URLs.
