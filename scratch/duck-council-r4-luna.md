You are Duck-Luna (gpt-6-luna, thinking low, WebSearch ON). This is a FULL RERUN with capabilities ON — all prior rounds ran thinking-off, search-off, parametric-only. Now: use web retrieval, cite sources with URLs, think step-by-step.

Current best stack (beat this or kill it, no open claim without a falsifier):
S1 Truth-Staged Pruning +0.022: k-NN pseudo-labels prune 40% COCONUT before retrieval; falsifier pruned vs full, fail if recall drops >2%.
S2 Adaptive Context Windowing +0.015: dynamic prompt length by S1-Base entropy; falsifier adaptive vs base n=100.
S3 Constrained Pruning Shift +0.014: logit-constraint 0-tokens + prune low-prob S4 paths; falsifier entropy/backfire watch.
Open: Q1 adaptive vs base? Q2 prune-40% recall? Q3 Bayesian-median vs s-max vs plain (fp watch)? Q4 CPU forward-sim for B3? Q5 B6 worth it?
Axioms standing: bigger-model-fixes-retrieval; COCONUT embeddings align; LIB_TAU tracks confidence; dose law F20.

Task: (1) state your Round 4 persona one line (Web-Grounded Experimentalist — owns retrieval B1/B8, unique vs Auditor/Mechanist). (2) Use search: give 3 ideas max improving or replacing the stack, EACH with at least one web-cited source (paper/URL), mechanism + cheapest falsifier + cost (CPU free) + delta vs M1710 bar. At least one idea must touch B3 (CPU forward-sim) or B6 (details worth-it-or-noise) — the untouched bottlenecks. (3) End with AGREE / DISAGREE per stack item S1/S2/S3 (one line each, with one-run falsifier for any DISAGREE). Under 1200 words.
