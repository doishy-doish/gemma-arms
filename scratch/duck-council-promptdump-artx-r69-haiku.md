FORECAST + SATISFIED: conversion verdict. Verdict first two lines.

Model: 2-layer/2-head E64 RoPE char transformer, 100,032 params (emb 832 + head 832 + ln_f 64 + 2x49,152). GIQ_plain=0.0856 (CI [0.0531,0.1272]), retention .4279, other cells 0. Frozen-W5 bound 0.139 (0/20). Exact f64 replica matches banked weights (W4 28/30, W5 0/30). Question: convert math (PDE/flow/quadratic/spectral) into a reduced simulator that MATCHES banked data and PREDICTS held-out interventions without paying dose?

Targets: SIG ignites @600, joint W4+W5 @1500 steps batch16 (27+26, fresh 51/60); identity W5=0 @48k items; cos(W4->W5 grad)=-0.046; untrained tied loop x2/x3/x4 = 10/2/1 of 30; warm @600: Muon TFtern .342, NorMuon .227 vs Adam .034@3000.

Routes: A quadratic/GN local (cosines, 1-step; no ignition). B flow ODE + layer PDE (SIG=kernel reparam; loop=autonomous field; system-ID risk). C mean-field/Wasserstein (d=64 finite-size risk). D Fourier closed form Z10/Z100 + ablation (forward-only seconds). E per-format scaling laws @300/600/1500. F tangent-kernel warm fine-tune (departure=ignition). Criterion: fit identity/Adam/<=600, pre-register predictions, score on SIG@1500 + Muon + loop counts.

QUESTIONS: (1) Which routes can reproduce ignition, not just slopes? Rank per target. (2) Minimal determined parameterisation given few-hundred banked scalars? (3) Missing dominating route + cheapest discriminating measurement? (4) SATISFIED with criterion YES/NO?

SCRATCHPAD PROTOCOL: VERIFY block (params 100,032; 1/0.0856=11.68; 54/60=0.90) before verdict. Structured 1-4.
