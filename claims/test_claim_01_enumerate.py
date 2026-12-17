"""Regression tests for claims/claim-01-enumerate.py (pinned in claim-01-pinned-spec.md, section 8).

Run: python3 -m pytest claims/test_claim_01_enumerate.py   (or: python3 claims/test_claim_01_enumerate.py)
"""
from fractions import Fraction as F
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import importlib.util
_spec = importlib.util.spec_from_file_location(
    "enum", os.path.join(os.path.dirname(__file__), "claim-01-enumerate.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)


def test_theta_5_switches_at_depth_1_and_is_excluded():
    first, deltas = E.run(F(5))
    assert first == 1
    assert deltas[0] == F(-1, 2)  # violates delta_1 > 0, so theta=5 is outside the interval


def test_theta_max_switches_exactly_at_depth_10():
    th = E.theta_max(10)
    assert th == F(5115, 512)
    first, deltas = E.run(th)
    assert first == 10
    assert deltas[9] == F(-1, 2)


def test_just_above_theta_max_does_not_switch_within_D():
    first, _ = E.run(F(1999, 200))  # 9.995
    assert first is None


def test_theta_10_never_switches():
    first, deltas = E.run(F(10))
    assert first is None
    assert all(d > 0 for d in deltas)


def test_comparator_never_negative():
    _, deltas = E.run(F(10**9))  # threshold unreachable: pure averaging
    assert min(deltas) >= 0


def test_delta_1_positive_for_every_inside_grid_theta():
    for th in E.GRID_IN:
        _, deltas = E.run(th)
        assert deltas[0] > 0, th  # first layer is 5 > 0, no switch at depth 1


def test_inside_grid_matches_closed_form_and_sign():
    for th in E.GRID_IN:
        first, deltas = E.run(th)
        assert first is not None and first <= E.D
        assert first == E.closed_form(th)
        assert deltas[first - 1] == F(-1, 2)


def test_outside_probes_fail_bound():
    for th in E.GRID_OUT:
        first, _ = E.run(th)
        assert first is None


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
