"""Claim 03 exact-arithmetic enumeration: per-layer thresholds theta_d.

Spec: claims/claim-03-pinned-spec.md. Mechanism as claims 01-02, except the threshold is a
vector theta = (theta_1..theta_D) in [0,10]^D. Layer d fires iff theta_d <= x_d (ties fire).
First switch: d*(theta; yhat) = min{d in 1..D : theta_d <= x_d}, else None.
Claim 03 is the d >= 2 convention: cells S_d for d = 2..D (depth 1 excluded as in claim 02).
Exact rational arithmetic throughout. Reuses claim 02's trajectory and scalar grid.
"""
import importlib.util, itertools, os
from fractions import Fraction as F

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("c2", os.path.join(_here, "claim-02-enumerate.py"))
C2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C2)

D = C2.D
TEN = F(10)
EPS = F(1, 1000)


def profiles():
    p = dict(C2.profiles())
    p["all-zero"] = [F(0)] * D
    return p


def xs_of(yhat):
    return C2.trajectory(yhat)  # x_1..x_D


def recursion_first_switch_vec(yhat, theta):
    """Run the pre-switch recursion x = x/2 + yhat/2 and return the first d with theta_d <= x_d."""
    x = F(0)
    for d in range(1, D + 1):
        x = x / 2 + yhat[d - 1] / 2
        if theta[d - 1] <= x:
            return d
    return None


def cell_first_switch(xs, theta):
    for j in range(1, D + 1):
        if theta[j - 1] <= xs[j - 1]:
            return j
    return None


def witness_interior(xs, d):
    th = [xs[j] + EPS if j < d - 1 else (F(0) if j == d - 1 else TEN) for j in range(D)]
    return th


def witness_tie(xs, d):
    return [xs[j] if j == d - 1 else TEN for j in range(D)]


def witness_above(xs, d):
    return [xs[j] + EPS if j == d - 1 else TEN for j in range(D)]


def witness_zero(d):
    return [F(0) if j == d - 1 else TEN for j in range(D)]


def check_profile(name, yhat):
    xs = xs_of(yhat)
    assert all(x + EPS <= TEN for x in xs), name  # witnesses stay in domain
    assert all(x < TEN for x in xs), name  # no-trigger witness valid
    report = {"name": name, "attained": set(), "cubes": 0, "scalar": 0, "pairs": 0}

    for d in range(2, D + 1):
        th = witness_interior(xs, d)
        assert recursion_first_switch_vec(yhat, th) == d == cell_first_switch(xs, th), (name, d, "interior")
        th = witness_tie(xs, d)
        assert recursion_first_switch_vec(yhat, th) == d == cell_first_switch(xs, th), (name, d, "tie")
        th = witness_above(xs, d)
        assert recursion_first_switch_vec(yhat, th) is None and cell_first_switch(xs, th) is None, (name, d, "above")
        th = witness_zero(d)
        assert recursion_first_switch_vec(yhat, th) == d == cell_first_switch(xs, th), (name, d, "zero")
        report["attained"].add(d)

    for d1, d2 in itertools.combinations(range(2, D + 1), 2):
        th = [F(0) if j in (d1 - 1, d2 - 1) else TEN for j in range(D)]
        assert recursion_first_switch_vec(yhat, th) == d1 == cell_first_switch(xs, th), (name, d1, d2)
        report["pairs"] += 1

    th = [TEN] * D
    assert recursion_first_switch_vec(yhat, th) is None, name

    # scalar cross-check against claim 02
    a = C2.analysis(yhat)
    pts, outside = C2.theta_grid(a)
    for t in pts + [outside]:
        vec = [t] * D
        got = recursion_first_switch_vec(yhat, vec)
        exp = C2.recursion_first_switch(yhat, t)
        assert got == exp, (name, t, got, exp)
        assert got == (min((d for d in range(1, D + 1) if xs[d - 1] >= t), default=None)), (name, t)
        report["scalar"] += 1

    # exhaustive cubes
    for choice in itertools.product([F(0), TEN], repeat=D):
        th = list(choice)
        pred = next((j for j in range(1, D + 1) if th[j - 1] == 0), None)
        assert recursion_first_switch_vec(yhat, th) == pred == cell_first_switch(xs, th), (name, "cube0", th)
        report["cubes"] += 1
    for choice in itertools.product([0, 1], repeat=D):
        th = [xs[j] if choice[j] else TEN for j in range(D)]
        pred = next((j + 1 for j in range(D) if th[j] == xs[j]), None)
        assert recursion_first_switch_vec(yhat, th) == pred == cell_first_switch(xs, th), (name, "cubex", th)
        report["cubes"] += 1
    if name in ("alternating", "spike-d1"):
        opts = [[F(0), xs[j], TEN] for j in range(D)]
        for th in itertools.product(*opts):
            th = list(th)
            pred = next((j + 1 for j in range(D) if th[j] <= xs[j]), None)
            assert recursion_first_switch_vec(yhat, th) == pred == cell_first_switch(xs, th), (name, "cube3", th)
            report["cubes"] += 1
    return report


if __name__ == "__main__":
    print(f"D = {D}; per-layer thresholds; cells d = 2..{D} (depth 1 excluded by convention)\n")
    for name, yhat in profiles().items():
        r = check_profile(name, yhat)
        print(f"{name:14s} attained depths = {sorted(r['attained'])}  "
              f"pairs checked = {r['pairs']}  scalar points = {r['scalar']}  cube vectors = {r['cubes']}  "
              f"-> all match")
    print("\nAll claim-03 checks passed (no mismatch).")
