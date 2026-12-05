You are Duck-Luna (gpt-6-luna, thinking low, WebSearch ON). R12 fresh-ideas + review round (this instance: EXPERIMENTALIST). Rail is STATELESS: this prompt is the FULL record, nothing outside it exists.

WORLD (frozen numbers, do not re-derive from memory):
- Competition: Enveda CASMI26, molecule-id mass spectra, <=25 SMILES per molecule_id, MRR@25 on InChIKey14. Classes C1/C2/C3; our lanes measure class2 (structure via other spectra) + blind (novel molecule, truth absent -> MRR 0 by construction).
- Rank law (banked M1760-M1761, tensor-verified): score=1/rank in-k else 0, no lists kept. Random baselines closed-form: median rank (N+1)/2, hit@k=min(N,k)/N, mean MRR=(1/N)*sum 1/r.
- Measured pools: full class2 window mean N=96.9 -> hit@50 51.55%, med 49, MRR@50 1/49=0.0204 (med 49 past top25 -> MRR@25 = 0). Median-8.5ppm pool N=40 -> hit@20 50.0% EXACT, med 20.5->21, MRR@25=1/21=0.0476. K10 formula-filtered mean N=20.6 -> hit@10 47.6%, med 11, MRR@25=1/11=0.0909.
- POLICY (M1762): top25 scoring only once repeated-run SYSTEM median <=25 (random median does not qualify). Full pool stays at hit@50.
- Floor doctrine (M1764): FLOOR = random median MRR@25 for the pool. Filters use inputs themselves to shrink N (mass->ppm window, formula->formula set); smaller N raises floor: 0 -> 0.0476 -> 0.0909. Median IS the floor.
- Niche overlay (M1765, metric.py NICHE_LAWS x10): mass window keep 0.4128 MEASURED, formula 0.515 MEASURED, adduct 0.5 PREDICTED, isotope M+1/M+2 0.6 PREDICTED, neutral-loss 0.7 PREDICTED, frag-subformula-tree 0.6 PREDICTED, N-rule+DBE 0.85 PREDICTED, Kendrick 0.8 PREDICTED, Zipf top-peak 0.7 PREDICTED, instrument/CE 0.9 PREDICTED. Overlay N0*prod(keep), optimistic (overlap only reduces gain). Chain from 96.9: 40/20.6/10.3/6.18/4.33/2.60/2.21/1.77/1.24/1.11; medians 20.5/10.8/5.65/3.59/2.66/1.80/1.60/1.38/1.12/1.06; floors 0.0476->0.5.
- Sidecar banked: mzAdan adduct annotation (2020), SIRIUS/CSI-FingerID fragmentation-tree+formula (MFAssignR formula assignment), MS-AGG aggregation learning, IsoMobil/CCS ion-mobility orthogonal filter (candidate NEW law), molecular-assembly MA from MS1 (already in R3 sidecar), LEAFBot plant library 2025.
- Glossary: COCONUT 2.0 natural-products DB 695,133 molecules / 63 collections (2024, sourced; 712k UNVERIFIED never use). M1710 bar for engine joins: pooled selmax +0.01, no member regress >0.02, fp not regressing. Standing: NO submission of any kind, CPU-only, single-variable, falsifier-gated, receipts.

TASKS (free text FIRST 2+ sentences, then verdicts; under 1200 words):
1. REVIEW our M1760-M1765 stack for errors: check the independence/product assumption, the floor=median definition, the past-cut zeros (med past k -> 0), the measured-vs-predicted labeling. Quote one span you verified and one you dispute or mark UNEXAMINED.
2. FRESH IDEAS: max 3 niche laws we MISSED (inputs->N shrink or rank movers), each with mechanism + predicted keep or rank gain + cheapest one-run falsifier + cost (CPU/GPU/operator) + predicted delta vs our floor ladder. At least one must use WebSearch with a 2024+ named source.
3. CRITIC: steelman ONE of our 8 PREDICTED keeps, KILL one (counter-evidence or derived arithmetic showing overlap/double-count).
4. SATISFACTION: YES only with ZERO open questions (else list them). Sources = full URLs, no URL = no credit.
