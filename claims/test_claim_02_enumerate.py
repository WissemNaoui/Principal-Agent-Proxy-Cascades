"""Regression tests for claims/claim-02-enumerate.py (spec: claims/claim-02-pinned-spec.md).

Run: python3 claims/test_claim_02_enumerate.py
"""
from fractions import Fraction as F
import importlib.util, os, itertools

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claim-02-enumerate.py")
_spec = importlib.util.spec_from_file_location("c2", _p)
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

PROFILES = E.profiles()


def test_closed_form_matches_recursion_on_all_profiles():
    for name, yhat in PROFILES.items():
        xs = E.trajectory(yhat)
        x = F(0)
        for d in range(1, E.D + 1):
            x = x / 2 + yhat[d - 1] / 2
            assert x == xs[d - 1], (name, d)


def test_all_10_reduces_to_claim_01():
    xs = E.trajectory(PROFILES["all-10"])
    for d in range(1, E.D + 1):
        assert xs[d - 1] == F(10) * (1 - F(1, 2) ** d)


def test_theta_at_x1_switches_at_depth_1_and_is_excluded():
    for name, yhat in PROFILES.items():
        x1 = E.trajectory(yhat)[0]
        assert E.recursion_first_switch(yhat, x1) == 1, name


def test_empty_interval_when_M_equals_x1():
    yhat = PROFILES["spike-d1"]
    a = E.analysis(yhat)
    assert a["M"] == a["x1"] == F(5)
    assert a["records"] == []
    for th in [F(5) + F(1, 10**6), F(6), F(10)]:
        assert E.recursion_first_switch(yhat, th) is None


def test_M_is_the_switch_by_D_upper_end():
    for name, yhat in PROFILES.items():
        a = E.analysis(yhat)
        if a["M"] <= a["x1"]:
            continue
        assert E.recursion_first_switch(yhat, a["M"]) is not None, name
        assert E.recursion_first_switch(yhat, a["M"] + F(1, 1000)) is None, name


def test_every_observed_first_switch_is_a_strict_record():
    # Exhaustive over critical points: every x_d and midpoints between consecutive sorted values.
    for name, yhat in PROFILES.items():
        a = E.analysis(yhat)
        if a["M"] <= a["x1"]:
            continue
        vals = sorted(set([v for v in a["xs"] if a["x1"] < v <= a["M"]]))
        pts = list(vals)
        for lo, hi in zip([a["x1"]] + vals[:-1], vals):
            pts.append((lo + hi) / 2)
        for th in pts:
            if th <= a["x1"]:
                continue
            d = E.recursion_first_switch(yhat, th)
            assert d is not None and d in a["records"], (name, th, d)


def test_every_strict_record_is_attained():
    for name, yhat in PROFILES.items():
        a = E.analysis(yhat)
        for d in a["records"]:
            th = a["xs"][d - 1]
            assert E.recursion_first_switch(yhat, th) == d, (name, d)


def test_increasing_profile_trajectory_is_monotone():
    xs = E.trajectory(PROFILES["increasing"])
    assert all(xs[i] < xs[i + 1] for i in range(len(xs) - 1))


def test_alternating_has_non_record_depths_and_non_monotone_x():
    a = E.analysis(PROFILES["alternating"])
    xs = a["xs"]
    assert any(xs[d] < xs[d - 1] for d in range(1, len(xs)))  # x_d not monotone
    assert set(range(2, E.D + 1)) - set(a["records"])  # some depths are non-records


def test_spike_mid_only_depth_5_attainable():
    a = E.analysis(PROFILES["spike-mid-d5"])
    assert a["records"] == [5]


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
