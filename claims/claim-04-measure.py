"""Claim 04: measure of the switch-by-D set under iid Uniform[0,10] thresholds (exact rationals).

Spec: claims/claim-04-pinned-spec.md. Reuses claim 02 (trajectory) and claim 03 (six profiles).
  q_d = x_d / 10,  r_d = 1 - q_d.
  P(d* = d) = q_d * prod_{j<d} r_j ;  P(no switch) = prod_{d=1}^D r_d.
"""
import importlib.util, itertools, os
from fractions import Fraction as F

_here = os.path.dirname(os.path.abspath(__file__))


def _load(fname, alias):
    spec = importlib.util.spec_from_file_location(alias, os.path.join(_here, fname))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


C2 = _load("claim-02-enumerate.py", "c2")
C3 = _load("claim-03-enumerate.py", "c3")

D = C2.D
TEN = F(10)


def profiles():
    return C3.profiles()


def qr(xs):
    q = [x / TEN for x in xs]
    r = [1 - x for x in q]
    return q, r


def formula(xs):
    """Return (P[d*=d] for d=1..D, P(no switch)) under iid Uniform[0,10]."""
    q, r = qr(xs)
    probs = []
    prefix = F(1)
    for d in range(D):
        probs.append(q[d] * prefix)
        prefix *= r[d]
    return probs, prefix  # prefix now = prod_{d=1}^D r_d = P(no switch)


def check_formula_partition(name, xs):
    probs, none = formula(xs)
    assert all(0 <= p <= 1 for p in probs) and 0 <= none <= 1, name
    assert sum(probs) + none == 1, name
    q, r = qr(xs)
    assert all(0 < ri <= 1 for ri in r), name
    p_le_D = 1 - none
    p_2_D = p_le_D - probs[0]
    assert p_2_D == 1 - q[0] - none, name
    return probs, none, p_2_D


def piecewise_shared_theta(xs):
    """Exact measure (in theta units, [0,10]) of {theta : first d with theta <= x_d is in 2..D}.
    Set for depth d: theta <= x_d and theta > max_{j<d} x_j  -> length max(0, x_d - max_{j<d} x_j)."""
    total = F(0)
    running = F(0)  # max_{j<d} x_j, with running = 0 at start (theta >= 0)
    for d in range(1, D + 1):
        x = xs[d - 1]
        if d >= 2:
            total += max(F(0), x - running)
        running = max(running, x)
    return total / TEN  # probability


def binary_check(name, xs):
    """theta_d iid in {0,10}; count vectors and their d*; compare with formula on this support."""
    counts = {}
    total = 0
    for choice in itertools.product([F(0), TEN], repeat=D):
        th = list(choice)
        d = C3.cell_first_switch(xs, th)
        counts[d] = counts.get(d, 0) + 1
        total += 1
    assert total == 2 ** D == 1024
    for d in range(1, D + 1):
        assert F(counts.get(d, 0), total) == F(1, 2 ** d), (name, d, counts.get(d, 0))
    assert F(counts.get(None, 0), total) == F(1, 2 ** D), name
    in_2_D = sum(counts.get(d, 0) for d in range(2, D + 1))
    assert F(in_2_D, total) == F(511, 1024), name
    return total, in_2_D


def flat_grid_check(name, xs, Dp=4):
    """theta_d uniform on {0..10} (11 values), D' = 4. Compare empirical count with product formula."""
    xs4 = xs[:Dp]
    vals = list(range(11))
    n = 0
    hits = [0] * (Dp + 1)  # index 0..Dp; index Dp+1 = none is tracked separately
    none = 0
    for th in itertools.product(vals, repeat=Dp):
        n += 1
        d = next((j + 1 for j in range(Dp) if F(th[j]) <= xs4[j]), None)
        if d is None:
            none += 1
        else:
            hits[d] += 1
    assert n == 11 ** Dp == 14641
    # product formula with q_d = #{g in 0..10 : g <= x_d} / 11
    q = []
    for x in xs4:
        cnt = sum(1 for g in vals if F(g) <= x)
        q.append(F(cnt, 11))
    prefix = F(1)
    for d in range(Dp):
        pred = q[d] * prefix
        assert F(hits[d + 1], n) == pred, (name, d + 1, hits[d + 1], n, pred)
        prefix *= (1 - q[d])
    assert F(none, n) == prefix, (name, none, n, prefix)
    return n, hits[1:], none


if __name__ == "__main__":
    print(f"D = {D}; iid Uniform[0,10] thresholds; exact rationals\n")
    for name, yhat in profiles().items():
        xs = C2.trajectory(yhat)
        probs, none, p_2_D = check_formula_partition(name, xs)
        print(f"== {name}")
        print(f"   P(d*=1) = {probs[0]}   P(2<=d*<=D) = {p_2_D} (~{float(p_2_D):.6f})   P(no switch) = {none}")
        pw = piecewise_shared_theta(xs)
        M = max(xs)
        assert pw == (M - xs[0]) / TEN, (name, pw)
        print(f"   shared-theta check: {pw} = (M - x1)/10 with M = {M}, x1 = {xs[0]}  ok")
        tot, in_2_D = binary_check(name, xs)
        print(f"   binary {{0,10}}^D: {tot} vectors, 2<=d*<=D count {in_2_D} -> 511/1024  ok")
        n, hits, none_c = flat_grid_check(name, xs)
        print(f"   flat grid D'=4 on {{0..10}}: {n} vectors, hits {hits}, none {none_c}  ok")
    print("\nAll claim-04 checks passed.")
