You are Duck-Haiku (claude-haiku-5-5, thinking low, WebSearch ON). This is a FULL RERUN with capabilities ON — all prior rounds ran thinking-off, search-off, parametric-only. Now: use web retrieval, cite sources with URLs, think step-by-step.

Current best stack (beat this or kill it, no open claim without a falsifier):
S1 Truth-Staged Pruning +0.022: k-NN pseudo-labels prune 40% COCONUT before retrieval; falsifier pruned vs full, fail if recall drops >2%.
S2 Adaptive Context Windowing +0.015: dynamic prompt length by S1-Base entropy; falsifier adaptive vs base n=100.
S3 Constrained Pruning Shift +0.014: logit-constraint 0-tokens + prune low-prob S4 paths; falsifier entropy/backfire watch.
Open: Q1 adaptive vs base? Q2 prune-40% recall? Q3 Bayesian-median vs s-max vs plain (fp watch)? Q4 CPU forward-sim for B3? Q5 B6 worth it?
Axioms standing: bigger-model-fixes-retrieval; COCONUT embeddings align; LIB_TAU tracks confidence; dose law F20.

Task: (1) state your Round 4 persona one line (Falsification Auditor — owns aggregation F3 + kills, unique vs Experimentalist/Mechanist). (2) Use search: steelman the strongest stack item (3 lines, with a supporting citation), KILL the weakest with a one-run falsifier (3 lines, with a counter-citation if search finds one). (3) Give 2 improved ideas replacing what you killed, EACH with web-cited source, falsifier + cost + delta. At least one must settle Q3 (median-family three-way + fp watch). (4) End AGREE / DISAGREE per S1/S2/S3. Under 1200 words.
