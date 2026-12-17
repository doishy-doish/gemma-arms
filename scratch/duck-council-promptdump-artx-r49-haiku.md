# Council R49 — deep interrogation: width generalization, "did it learn the pattern?", sig-id offset proposal

You are one seat (Luna or Haiku; identical text sent to both, isolated first forecasts) of the HALT-R external council. Oss excluded. Claim cites must be numbers or text in this brief. The user directs: question everything before any new experiments fire. Answer with: (1) your ranked mechanism for frozen-width decay, (2) verdict on the offset proposal vs alternatives, (3) ranked decisive experiments with thresholds+costs, (4) forecasts for the four items listed, (5) any banked claim the literature reopens.

## Banked facts (100,032-param char transformer, MSD addition, abacus = rotary indexed by significance-from-right)

- Fresh abacus W4 @4800 (seeds): trained ~93-95% pooled; frozen W5 mean 79.9% (66.3-87.7), W6 16.4%, W7 ~1.9%. Normal-position control frozen W5+ = 0.000 all seeds/doses.
- Hop5 bin (trained W5): frozen W6 sig0 (units place) collapses to 38.5-43.0%; W7 sig0 35.0-39.0%. Hop7 bin: W8 sig0 97.5-99.0%. Units is the most-trained id, yet fails first at hop5.
- Hop-trained frozen radius grows: hop7 bin on ctx48 shell, frozen W9/W10/W11/W12 = 92.0/89.8/89.4/75.5% (zero training). M7: skip15s31 bin on ctx96 shell frozen W20 59.8%, W22 52.3%, W24 41.1% (n200/cell).
- NoPE arm (HR093): 2.03/3.90% at @2400 — catastrophic. Abacus2 (unique operator ids, collision fix): frozen W5 mean 34.4% vs abacus 70.2% — removing collisions made transfer WORSE.
- Filler detail: during width-W training, rotary ids above W+1 up to L-1 are exercised as padding positions after the answer. High ids are trained as filler, untrained as digit-significance.
- Arity wall: ternary staged s31 pooled 94.8% (M6) yet frozen 4-term = 0% in every arm ever run. Subtraction (normal positions, W3): 81.7%@4800, frozen W4 = 0%.

## Literature (fetched this session)

- McLeish et al. 2405.17399: learned Abacus embeddings (significance from number start) + input injection (input embedding added at every layer) + looped (recurrent) block. Train operands ≤20 digits (all length combos), 1 GPU-day → up to 99% on 100-digit addition; extreme OOD both operands 100-160 digits; subtraction extrapolates too. Injection+loops took addition 92% → near-perfect.
- Kazemnejad et al. 2305.19466: NoPE OUTPERFORMS RoPE/ALiBi/APE for length generalization across tasks; scratchpad not always helpful, format-dependent.
- Lee et al. 2307.03381: LSD-first scratchpad formats transform learnability (phase transitions); CoT intermediate steps improve sample complexity.
- Nye et al. 2112.00114: scratchpad (intermediates in context) enables multi-step computation in pretrained LMs.

## Indictments to answer (question everything)

Q1 MECHANISM: Rank candidate causes of frozen decay: (a) untrained high significance ids, (b) operator-id shift at eval width ('+' id = W moves), (c) longer-sequence rotary/attention drift, (d) answer-length/start-anchor effects. Which single theory predicts the sig0-units collapse at hop5->W6 while W5 pooled stays 70-80%? Note abacus2 evidence against (b): de-colliding operators hurt.
Q2 McLeish extrapolated 20->100+ digits. Does that falsify (a)? What differs: learned additive embeddings vs our rotary-indexed ids, input injection, looped block, all-lengths training mixture, scale? Name the most likely load-bearing difference.
Q3 Our NoPE = 2-4% vs Kazemnejad NoPE-best: is our NoPE arm valid evidence against NoPE, or an implementation/regime artifact? What check settles it?
Q4 PROPOSAL under review: significance-id offset augmentation — train W4 abacus with random global sig shift +k (k in 0..8 per example), eval frozen W5-W12 ctx48. Steelman the kill: does shifting destroy the sig0 anchor the model needs? Compare alternatives: all-widths mixture single run; input injection (0 extra params); looped block (weight sharing, 0 extra params); LSD carry-token scratchpad.
Q5 CAPACITY: is a width-free rule representable at 100,032 params, or are specialist hops the right answer at this scale? What measurement distinguishes capacity-binding from training-signal-binding?
Q6 ARITY vs WIDTH: is 4-term=0 the same mechanism as width decay or distinct (format arity hardcoded)? Would a width fix imply an arity fix?

## Forecasts requested (numbers, not ranges-of-ranges)

(i) Offset-augmented W4 bin: frozen W12 pooled accuracy. (ii) Input-injection variant fresh W4: frozen W6 accuracy. (iii) Looped-block fresh W4: frozen W6 accuracy. (iv) All-widths fresh training at W12 @9600 steps: trained W12 accuracy. Plus: probability the width-free rule is reachable at 100K params at all by any of these.

## MANIFOLD / CLOSURE RE-VOTE framing

This round's output is a ranked experiment list (thresholds + draw costs, 38,400 draws = 2400 steps x bs16 per run) replacing speculation. Flag any banked claim above you now suspect (especially NoPE arm validity, abacus2 reading, "digit-local algorithm" framing) with the falsifiable check that settles it. Claim cites must be numbers.
