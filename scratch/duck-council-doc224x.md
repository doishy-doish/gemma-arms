HAL T-R council round (doc224x). Verify first: delivered params = 100032, E=64, fresh60 eval n=60. Restate both in your reply or your verdict is discarded.

CONTEXT: 100,032-param transformer learns 2-digit addition (binary fresh60 max 60). Ceiling ~52-55 immobile for 2 waves; all wins are ignition reliability. Wave1 (56 runs, seeds 9201/9202/9206/9207): mtp03 {52,53,52,49} best; lr-halving, ema-slow-teacher, loop-K4, multi-format all reliable ~46-50; pos-sig dead.
Wave2 winners-stack (47 runs, scored): loop4+lr-half paired median +5.5 vs loop4, 6/6 seeds >=48 (most reliable yet). filt2+lr-half median +8 (one -12 seed). Stacking onto mtp03 FAILED: mtp+lr-half -2.5, mtp+ema-teacher -2.5 paired median vs mtp03 alone. Double steps (3000) flat. Batch8+mtp DEAD {21,5,0,0}. mtp03 on 5 fresh seeds {43,50,53,55,28}: 8/9 cumulative >=43. Pos-id+loop4 ternary anomaly: binary low but tern60 {44,30,33,30}.
Wave3 JUST FIRED (48 jobs, results pending): reversed-output arm (ALGA-style), multiplication arms (plain + per-digit partial products), coup position mode (significance-coupled, same coordinate both operands), loop4+reversed, and composition test: phase1 addition -> phase2 multiplication warm-start vs fresh multiplication matched dose.

QUESTIONS:
1. FORECAST per wave3 config (reversed, mul-plain, mul-partials, coup, composition): ignite or dead, fresh60 band. Which single config is your pick?
2. The ceiling refuses to move (~52-55) while reliability saturates. What mechanism breaks ceiling vs reliability, specifically at 100k params? Name buildable mechanisms we have NOT listed: prior rounds gave arith-units, distillation, outcome-reward RL, cross-task pretraining, operand-masked loss, RASP init, SWA. Go beyond those or say which of those breaks ceiling (not just reliability) and why.
3. pos-id ternary anomaly: real signal or artifact? What test decides?
4. SATISFIED YES/NO: is our mechanism list saturated? If NO, name missing ones.

End with: VERIFY 100032/E64/n60 present, each forecast, SATISFIED YES or NO.