PASSBAR: attack closeness first. Name the strongest counter-reading that fits ALL numbers below. Honest NONE / cannot-transfer is valid and valuable. Propose exactly ONE cheapest next discriminating test (compute seconds) and its pinned prediction. Do not praise, do not soften. Close-and-stronger outranks far-and-weak (owner D3).

Slate progress for a tiny arithmetic project (goal: universal long subtraction/multiplication, zero-shot width, certified exactness):

1. FLOAT PREFIX-TREE (weight-shared binary-tree scan, S=4 float state, trained W<=256 only): GH packed 4 seeds ALL exact 1.0 at W100 (n30), W1000 (n20), W10000 (n5). Sequential depth 2*ceil(log2 W)+1 (21@W1000, 29@W10000) vs 4010 ticks for the 1D strip NCA anchor (which also hits exact 1.0 at W2000 n10 but at 2093s eval).

2. DIFFLOGIC TWIN (2-layer fuzzy gate circuits, snapped at inference): soft model W8 exact ~0.85-0.90, loss plateau 0.04-0.08 (float twin reaches ~1e-4). Snapped combine table IS fully associative (0/4096 triple violations) but pad-identity fails (14/16) and snapped end-to-end (exhaustive W<=3, 1,010,100 cases) is 89% wrong: leaf encoder + float readout are not snap-aligned. STE phase (forward snapped, backward soft) queued on GH.

3. POINTER-TAPE VM (27-op ISA with SBB macro + length ops): hand-written ripple program exact on 300 random unaligned cases + W100 aligned; naive evolution from scratch (pop160 x 250 gens) plateaus at exact 0/16 train cases.

Attack: which of these three is a dead end dressed as progress? What single cheapest test discriminates the survivor claims (float-tree depth transfer at n=5? DL STE snap alignment? evolution-with-curriculum vs guided synthesis for pointer programs)? Numbers above are the whole evidence base; small-n flags are intentional.

739. COUNT739
PASSBAR: attack closeness first. Name the strongest counter-reading that fits ALL numbers below. Honest NONE / cannot-transfer is valid and valuable. Propose exactly ONE cheapest next discriminating test (compute seconds) and its pinned prediction. Do not praise, do not soften. Close-and-stronger outranks far-and-weak (owner D3).