"""SWORD isolation (non-cumulative) arms 11/12/13 + recall locks.

Locks the level->stage mapping so -c3q1/CE-alone/adduct-alone benches measure
single-cut marginals: raw 11/12/13 apply exactly one stage, cumulative 0-3 keep
>= semantics. All cut helpers are recall-locked (unknown kept, empty->uncut).
"""
import sys
sys.path.insert(0, "src")

from mscpu import run as R


def test_stage_applies_cumulative_levels():
    # 0=off: nothing applies
    for stage in (1, 2, 3):
        assert R.sword_stage_applies(0, stage) is False
    # cumulative: level N applies stages <= N
    assert R.sword_stage_applies(1, 1) is True
    assert R.sword_stage_applies(1, 2) is False
    assert R.sword_stage_applies(1, 3) is False
    assert R.sword_stage_applies(2, 1) is True
    assert R.sword_stage_applies(2, 2) is True
    assert R.sword_stage_applies(2, 3) is False
    assert R.sword_stage_applies(3, 1) is True
    assert R.sword_stage_applies(3, 2) is True
    assert R.sword_stage_applies(3, 3) is True


def test_stage_applies_isolation_arms():
    # 11=prec-only, 12=CE-only, 13=adduct-only: exactly one stage each
    for raw, only_stage in ((11, 1), (12, 2), (13, 3)):
        for stage in (1, 2, 3):
            assert R.sword_stage_applies(raw, stage) is (stage == only_stage), \
                (raw, stage)


def test_stage_applies_bad_input_never_cuts():
    # 99 would pass >= (blocked in practice by argparse choices=); unparseable/negative never cut
    for bad in (None, "", "x", -1):
        for stage in (1, 2, 3):
            assert R.sword_stage_applies(bad, stage) is False, (bad, stage)


def test_cut_unknown_keys_never_cut():
    keys = ["a", "b", "c"]
    kept, n0, n1, fb = R.sword_cut_cands(keys, {"a": 100.0}, 100.0, ppm=8.5)
    assert kept == keys and fb == 0.0  # b/c unknown-prec kept
    kept, n0, n1, fb = R.sword_cut_ce(keys, {"a": 10.0}, 12.0)
    assert kept == keys and fb == 0.0  # b/c unknown-CE kept
    kept, n0, n1, fb = R.sword_cut_adduct(keys, {"a": "[M+H]+"}, "[M+H]+")
    assert kept == keys and fb == 0.0  # b/c unknown-adduct kept


def test_cut_empty_after_falls_back_uncut():
    keys = ["a", "b"]
    kept, n0, n1, fb = R.sword_cut_cands(keys, {"a": 100.0, "b": 200.0}, 300.0, ppm=8.5)
    assert kept == keys and fb == 1.0  # recall lock: all cut -> uncut
    kept, n0, n1, fb = R.sword_cut_ce(keys, {"a": 10.0, "b": 60.0}, 200.0)
    assert kept == keys and fb == 1.0
    kept, n0, n1, fb = R.sword_cut_adduct(keys, {"a": "[M+H]+"}, "[M+Na]+")
    assert kept == keys and fb == 1.0


def test_cut_unknown_query_is_noop():
    keys = ["a"]
    kept, n0, n1, fb = R.sword_cut_ce(keys, {"a": 10.0}, None)
    assert kept == keys and fb is None
    kept, n0, n1, fb = R.sword_cut_adduct(keys, {"a": "[M+H]+"}, "")
    assert kept == keys and fb is None
