PASSBAR: numeric predictions for the frozen sequential spec below: (a) median paired ignition-step ratio warm/cold (both-ignite seeds), (b) P(median ratio<0.5), (c) warm S3 fresh60 median @30000, (d) P(warm ignites<=30000 on >=4/5 seeds), (e) subgroup: ratio for stage1-ignited seeds vs stage1-unignited seeds. State censored-seed handling. No invented board numbers. CAP 100,032 HARD (unchanged).

SPEC (frozen, doc392): Stage1 in-job: T5 --holdcarry3 @10000 seeds {9201,9202,9206,9207,9208} (known stage1 ignition: 9202/9206/9208 ignited, 9201/9207 not). Stage2 warm: --init warm from stage1 bin, arm S3 (LSD subtraction, borrow propagation) @30000. Cold control: S3 cold @30000 same seeds. Endpoint: ignition step = first traj mark ownBin44>=44, censored 30000. Peer falsifier: median ratio <0.5 = strong transfer; ~1 none; >1 interference. Known confound: positive shift cannot separate meta-abstraction from shared-feature better-init at 2 tasks — predict the MEASUREMENT, name which mechanism you bet on.

COLD S3 BASELINE (loop1 @30000, verified): 9201 ign ~3k, 9202 ~10k, 9206 ~25k, 9207 censored@30k (ignited @60k in a 100k run); 9208 from 8-seed batch (4/8 ignited @30k, batch med fresh 19.5). S3 prompts use '+' bytes w/ subtraction semantics; architecture/layout identical across arms; warm init loads stage1 bin directly.

CONTEXT: T5 carry holdout bar met (unseen chain>=3 med .962/.885, same weights W6=0). Cross-op zero-shot 0/25 already measured (instant transfer absent). This test asks sequential: does carry training cheapen borrow acquisition?

PASSBAR as line 1. CAP 100,032 HARD.
