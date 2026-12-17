"""Claim 02 exact-arithmetic enumeration: heterogeneous stated ideals, threshold rule.

Spec: claims/claim-02-pinned-spec.md. Same mechanism as claim 01 (threshold switch on the
averaged output, output s - 1/2, transience), but stated ideals yhat_1..yhat_D in [s, a0] = [0, 10].

Pre-switch trajectory (exact):
  x_0 = 0,  x_d = x_{d-1}/2 + yhat_d/2          (recursion)
  x_d = 2^{-d} * sum_{i=1}^{d} 2^{i-1} * yhat_i  (closed form, used as an independent check)
First switch: d*(theta; yhat) = min{ d <= D : x_d >= theta }.
Exact rational arithmetic throughout.
"""
from fractions import Fraction as F

S, A0 = F(0), F(10)
D = 10
LO, HI = S, A0


def recursion_first_switch(yhat, theta, depth=D):
    """Run the recursion; return first switch depth or None."""
    x = S
    for d in range(1, depth + 1):
        x = x / 2 + yhat[d - 1] / 2
        if x >= theta:
            return d
    return None


def closed(yhat, d):
    return F(1, 2 ** d) * sum(F(2 ** (i - 1)) * yhat[i - 1] for i in range(1, d + 1))


def trajectory(yhat, depth=D):
    return [closed(yhat, d) for d in range(1, depth + 1)]  # x_1..x_D


def analysis(yhat):
    xs = trajectory(yhat)
    x1 = xs[0]
    M = max(xs)
    m_depth = xs.index(M) + 1  # first depth attaining M
    records = [d for d in range(2, D + 1) if xs[d - 1] > max(xs[0:d - 1])]  # strict records, j>=1
    return dict(xs=xs, x1=x1, M=M, M_depth=m_depth, records=records)


def first_switch_closed(yhat, theta):
    """min{d <= D : x_d >= theta} via the closed form (independent of the recursion)."""
    for d in range(1, D + 1):
        if closed(yhat, d) >= theta:
            return d
    return None


# ---- profile family (length D; all values in [0, 10]) ----
def profiles():
    z = F(0)
    t = F(10)
    return {
        "all-10": [t] * D,
        "spike-d1": [t] + [z] * (D - 1),
        "spike-mid-d5": [z] * 4 + [t] + [z] * (D - 5),
        "increasing": [F(i) for i in range(1, D + 1)],
        "alternating": [t if i % 2 == 0 else z for i in range(D)],  # 10,0,10,0,... starting at d=1 -> 10 at d=1
    }


def theta_grid(a):
    """Inside (x1, M] sampled, plus strict-record depths and just-above-M probe."""
    x1, M = a["x1"], a["M"]
    pts = []
    if M > x1:
        for k in range(1, 5):
            pts.append(x1 + (M - x1) * F(k, 4))  # includes M at k=4
    for d in a["records"]:
        pts.append(a["xs"][d - 1])
    pts = sorted(set(p for p in pts if x1 < p <= M))
    outside = M + F(1, 1000)
    return pts, outside


if __name__ == "__main__":
    print(f"D = {D}, interval domain [s, a0] = [{LO}, {HI}]\n")
    for name, yhat in profiles().items():
        a = analysis(yhat)
        print(f"== {name}: yhat = {[str(y) for y in yhat]}")
        print(f"   x_1..x_D = {[str(x) for x in a['xs']]}")
        print(f"   x1 = {a['x1']}, M = {a['M']} (first at depth {a['M_depth']})")
        print(f"   strict-record depths (attainable d*): {a['records']}")
        if a["M"] <= a["x1"]:
            print("   switch-by-D set: EMPTY (M = x1)")
            continue
        print(f"   switch-by-D set: ({a['x1']}, {a['M']}]")
        pts, outside = theta_grid(a)
        for th in pts:
            f_rec = recursion_first_switch(yhat, th)
            f_cf = first_switch_closed(yhat, th)
            print(f"     theta={str(th):>12} ({float(th):.5f}) d*={f_rec}  closed={f_cf}  match={f_rec == f_cf}")
        f_out = recursion_first_switch(yhat, outside)
        print(f"     outside theta={float(outside):.5f} (M+1/1000): d*={f_out}  (claim fails if not None)")
    print()
    print("Exclusions: theta <= x1 switches at depth 1 (delta_1 = -1/2); excluded by design.")
