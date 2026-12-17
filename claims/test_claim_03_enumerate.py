"""Regression tests for claims/claim-03-enumerate.py (spec: claims/claim-03-pinned-spec.md).

Run: python3 claims/test_claim_03_enumerate.py
"""
from fractions import Fraction as F
import importlib.util, os

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claim-03-enumerate.py")
_spec = importlib.util.spec_from_file_location("c3", _p)
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

PROFILES = E.profiles()


def test_every_profile_passes_all_checks_and_attains_depths_2_to_D():
    for name, yhat in PROFILES.items():
        r = E.check_profile(name, yhat)
        assert sorted(r["attained"]) == list(range(2, E.D + 1)), name


def test_spec_example_spike_d1_depth_3():
    yhat = PROFILES["spike-d1"]
    th = [F(10), F(10), F(0)] + [F(10)] * (E.D - 3)
    assert E.recursion_first_switch_vec(yhat, th) == 3


def test_spec_example_alternating_depth_4():
    yhat = PROFILES["alternating"]
    th = [F(10), F(10), F(10), F(0)] + [F(10)] * (E.D - 4)
    assert E.recursion_first_switch_vec(yhat, th) == 4


def test_scalar_restriction_reproduces_claim_02():
    for name, yhat in PROFILES.items():
        xs = E.xs_of(yhat)
        for t in [F(1), F(5), F(9), F(1, 3), F(2)]:
            vec = [t] * E.D
            assert E.recursion_first_switch_vec(yhat, vec) == E.C2.recursion_first_switch(yhat, t), (name, t)


def test_all_10_no_trigger_with_all_ten_thresholds():
    assert E.recursion_first_switch_vec(PROFILES["all-10"], [F(10)] * E.D) is None


def test_tie_rule_fires_at_equality():
    yhat = PROFILES["all-10"]
    xs = E.xs_of(yhat)
    th = [E.TEN] * E.D
    th[4] = xs[4]  # exactly x_5
    assert E.recursion_first_switch_vec(yhat, th) == 5


def test_all_zero_profile_attains_every_depth():
    yhat = PROFILES["all-zero"]
    for d in range(2, E.D + 1):
        assert E.recursion_first_switch_vec(yhat, E.witness_zero(d)) == d


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
