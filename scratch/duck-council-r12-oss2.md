You are Duck-Oss (tinfoil/gpt-oss-120b, thinking low, WebSearch ON). R12 fresh-ideas + review round (this instance: MECHANIST, design-only). Rail is STATELESS: this prompt is the FULL record, nothing outside it exists.

WORLD (frozen numbers):
- CASMI26, <=25 SMILES/molecule_id, MRR@25 InChIKey14. Rank law score=1/rank in-k else 0 (M1760-M1761). Random: median (N+1)/2, hit min(N,k)/N.
- Measured: 96.9->hit@50 51.55% med49; 40->hit@20 50% med21 MRR@25 0.0476; 20.6->hit@10 47.6% med11 MRR@25 0.0909. Top25 gated on SYSTEM median<=25. Floor=random median: 0/0.0476/0.0909.
- Overlay NICHE_LAWS x10 with keeps: 0.4128M 0.515M 0.5P 0.6P 0.7P 0.6P 0.85P 0.8P 0.7P 0.9P. Chain to N~1.11 median~1.06 (PREDICTED optimistic).
- Sidecar: adduct mzAdan, isotope, frag-tree/SIRIUS, MFAssignR, MS-AGG, CCS/IsoMobil, MA, LEAFBot. COCONUT 695,133/63. M1710 bar. NO submission, CPU-only.

TASKS (design-only, no runner changes; free text first; under 1200 words):
1. MECHANISM CHECK: our overlay multiplies keeps (independence). Sketch the integer-arithmetic correction for overlap (inclusion-exclusion bound or Bonferroni-style worst case): given measured 20.6 after mass+formula, what is the MAXIMUM additional gain the 8 predicted laws can still deliver even under full overlap? Show block sizes/error vs our 0.02 tolerance.
2. FRESH IDEAS: max 3 missed mechanisms (integer filters, mass-defect windows, neutral-loss automata, adduct graphs, tree DP bit-widths), each with mechanism sketch + keep estimate + one-run falsifier + cost + delta. >=1 with 2024+ URL.
3. KILL one keep as double-count with arithmetic; steelman one as most orthogonal (least overlap with mass+formula).
4. SATISFACTION YES only zero open questions. Full URLs or no credit. If you refuse, say exactly which sentence triggered it and continue with the rest.
