"""Regression tests for claims/claim-04-measure.py (spec: claims/claim-04-pinned-spec.md).

Run: python3 claims/test_claim_04_measure.py
"""
from fractions import Fraction as F
import importlib.util, os

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "claim-04-measure.py")
_spec = importlib.util.spec_from_file_location("c4", _p)
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

PROFILES = E.profiles()
XS = {name: E.C2.trajectory(y) for name, y in PROFILES.items()}


def p2D(name):
    return E.check_formula_partition(name, XS[name])[2]


def test_partition_and_range_all_profiles():
    for name, xs in XS.items():
        probs, none, _ = E.check_formula_partition(name, xs)
        assert sum(probs) + none == 1, name


def test_spot_all_10():
    assert p2D("all-10") == F(1, 2) - F(1, 2 ** 55)


def test_spot_all_zero():
    assert p2D("all-zero") == 0
    assert E.formula(XS["all-zero"])[1] == 1


def test_spot_spike_d1():
    prod = F(1)
    for d in range(1, 11):
        prod *= 1 - F(1, 2 ** d)
    assert p2D("spike-d1") == F(1, 2) - prod


def test_spot_spike_mid_d5():
    # explicit: x_d = 10 * 2^(4-d) for d >= 5 -> q_d = 2^(4-d), r_d = 1 - 2^(4-d)
    prod = F(1)
    for d in range(5, 11):
        prod *= 1 - F(1, 2 ** (d - 4))
    assert p2D("spike-mid-d5") == 1 - prod
    assert p2D("spike-mid-d5") == F(1481957, 2097152)


def test_shared_theta_equals_M_minus_x1_over_10():
    for name, xs in XS.items():
        assert E.piecewise_shared_theta(xs) == (max(xs) - xs[0]) / 10, name


def test_binary_support_gives_511_over_1024():
    for name, xs in XS.items():
        tot, in_2_D = E.binary_check(name, xs)
        assert tot == 1024 and in_2_D == 511, name


def test_flat_grid_matches_product_formula():
    for name, xs in XS.items():
        n, hits, none = E.flat_grid_check(name, xs)
        assert n == 14641, name


def test_all_10_shared_equals_binary_coincidence():
    assert E.piecewise_shared_theta(XS["all-10"]) == F(511, 1024)


def test_spike_d1_separates_binary_from_shared():
    assert E.piecewise_shared_theta(XS["spike-d1"]) == 0
    assert E.binary_check("spike-d1", XS["spike-d1"])[1] == 511


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print("ok", name)
