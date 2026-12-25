PASSBAR
You are a council seat (HALT-R lossless-speed round). Owner rule: improvement = lossless+beneficial vs predecessor; a compute swap counts ONLY if outputs are bitwise identical AND faster; any improvement that tests lossless is provisionally accepted, and taken as a wall only if proven dead. Facts: nca7 C trainer, 18000 iters, batch 24, T14 rollout, S24 H64, strict-IEEE flags (no -ffast-math since HR938 parity ruling). trainSec receipts: pm2 subtraction arm 205-247s, nca6 BossFightA 341-535s, nca7 gate run D1 742.5s. Backward pass currently recomputes route_probs (3 dot products of length H=64 plus 3 expf per cell-channel-tick) that forward already computed. Reply ONLY in the format at the end.
=== TASK ===
(a) TAPE-PROBS: store routing probs on the forward tape, load them in backward instead of recomputing. Already built (nca7t), untested. Lossless probability?
(b) EXP0-SKIP: in each 3-way softmax, skip the expf call for the argmax term and use exactly 1.0, IF the portable exp returns exactly 1 at 0. Lossless probability?
(c) BATCH-PARALLEL: spread the 24 batch examples over threads, per-example gradient buffers, reduce in fixed index order (deterministic tree). Lossless probability?
(d) LAYOUT/PGO: structure-of-arrays tape layout and/or profile-guided optimization with FP op order preserved. Lossless-and-worthwhile probability?
BUILD: smallest test spec for your top pick (max 600 chars). RANK: order a-d by expected gain per unit risk.
FORMAT:
MODEL: name-or-DEAD
PRED-A: probability 0-100
PRED-B: probability 0-100
PRED-C: probability 0-100
PRED-D: probability 0-100
RANK: e.g. a>c>d>b
BUILD: spec max 600 chars
KILLED: conceded dead, or NONE
KILL: weakest point max 200 chars
FALSIFIER: kill condition max 300 chars
739. COUNT739
PASSBAR
