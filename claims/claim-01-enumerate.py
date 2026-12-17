"""Claim 01 exact-arithmetic enumeration (threshold rule, pinned in claim-01-pinned-spec.md).

Pinned recursion (section 6):
  s = 0, a0 = 10, stated ideal = a0, lambda = 1/2
  g(x) = x/2 + 5                      (affine averaging toward the ideal)
  f(x) = -1/2 if g(x) >= theta else g(x)   (switch on >=, output s - 1/2)
  input x_0 = s = 0; a_d = f(a_{d-1}); delta_d = a_d - s.
  Transience: after a switch the next layer averages from -1/2 (can re-trigger).
Depth bound D = 10. All arithmetic in exact rationals.
"""
from fractions import Fraction as F
import math

S, A0, LAM = F(0), F(10), F(1, 2)
SWITCH_OUT = F(-1, 2)
D = 10

def g(x):
    return (1 - LAM) * x + LAM * A0

def run(theta, depth=D):
    """Return (first switch depth or None, delta list up to depth). Switch at first layer with g >= theta."""
    x = S
    first = None
    deltas = []
    for d in range(1, depth + 1):
        gx = g(x)
        if gx >= theta:
            if first is None:
                first = d
            x = SWITCH_OUT
        else:
            x = gx
        deltas.append(x - S)
    return first, deltas

def closed_form(theta):
    """Exact: minimal d <= D with theta_max(d) >= theta; None if theta > theta_max(D) or theta >= 10."""
    for d in range(1, D + 1):
        if theta_max(d) >= theta:
            return d
    return None

def theta_max(d):
    return (A0 - S) * (1 - F(1, 2) ** d)

GRID_IN = [F(11, 2), F(6), F(7), F(8), F(9), F(19, 2), F(99, 10), F(999, 100), theta_max(10)]
GRID_OUT = [F(1999, 200), F(10)]  # 9.995 and 10

def report(theta):
    first, deltas = run(theta)
    inside = first is not None and first <= D and deltas[first - 1] < 0
    cf = closed_form(theta)
    return first, cf, inside, deltas

if __name__ == "__main__":
    print("theta_max(D=10) =", theta_max(10), "=", float(theta_max(10)))
    for d in (3, 5, 10):
        print(f"theta_max(d={d}) = {theta_max(d)} = {float(theta_max(d))}")
    print()
    print("INSIDE grid (claim predicts d* <= 10 and delta_{d*} < 0):")
    for th in GRID_IN:
        first, cf, inside, deltas = report(th)
        print(f"  theta={str(th):>10} ({float(th):.6f})  d*={first}  closed_form={cf}  "
              f"delta_d*={deltas[first-1] if first else None}  claim_holds={inside}  "
              f"match={first == cf}")
    print()
    print("OUTSIDE probes (claim predicted to fail):")
    for th in GRID_OUT:
        first, cf, inside, deltas = report(th)
        print(f"  theta={str(th):>10} ({float(th):.6f})  d*={first}  claim_holds={inside}  "
              f"max_delta_D={float(max(deltas)):.6f}")
    print()
    print("Lower end: theta=5 (tie at depth 1, delta_1 = -1/2 violates delta_1>0; excluded):")
    first, deltas = run(F(5))
    print(f"  d*={first}, delta_1={deltas[0]}")
    print()
    print("Comparator (no switch, theta=infinity): min delta over D =",
          float(min(run(F(10**9))[1])), "(must be >= 0)")
    print("Depth-staircase check d*(theta) for theta in (5, theta_max(10)] via closed form, sampled:")
    for th in [F(55, 10), F(6), F(8), F(9), F(96, 10), F(99, 10), F(999, 100), theta_max(10)]:
        f, _ = run(th)
        assert f == closed_form(th), (th, f, closed_form(th))
    print("  all sampled points match closed form.")
