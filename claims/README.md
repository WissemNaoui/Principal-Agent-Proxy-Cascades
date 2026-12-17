# Claims 01–04: index, what is established, what is not

Status: claims 01–04 complete; direction parked.

## The model in one paragraph

A chain of delegation P → A₁ → … → A_D (D = 10, s = 0, a₀ = 10). Each layer averages its input toward its stated ideal ŷ_d ∈ [0, 10] with weight ½: g(x) = ½x + ½ŷ_d. If g(x) reaches the layer's threshold (scalar θ, or per-layer θ_d), the layer outputs s − ½ instead — the switch, standing for capture by a downstream constituency whose true preference lies below the status quo. Otherwise the output is g(x). After a switch the next layer averages from −½ (transience); only the first switch enters the claims. Signed progress: δ_d = a_d − s; inversion: δ_{d*} < 0. Regime: all stated ideals on the instruction side (R1); the switch-removed comparator provably never inverts (convex-hull lemma); the switch is the only route to δ < 0.

## The four claims

| Claim | Question | Result |
|---|---|---|
| [01](claim-01-pinned-spec.md) | Scalar θ, ŷ ≡ 10: which θ first switch by depth 10? | Exactly θ ∈ (5, 5115/512]; d*(θ) = ⌈log₂(10/(10 − θ))⌉. |
| [02](claim-02-pinned-spec.md) | Heterogeneous ŷ_d ∈ [0, 10], scalar θ, per profile. | Switch-by-D set (x₁, M], M = max_{d≤D} x_d, x_d = 2⁻ᵈ Σ_{i≤d} 2^{i−1} ŷ_i; attainable depths = strict records of x_d. |
| [03](claim-03-pinned-spec.md) | Per-layer thresholds θ_d. | First switch at d iff θ_d ≤ x_d and θ_j > x_j (j < d) — cell S_d; every depth 2–10 attainable for every profile; scalar restriction reproduces 02. |
| [04](claim-04-pinned-spec.md) | θ_d iid Uniform[0, 10]: probability of a switch by depth 10. | P(d* = d) = q_d ∏_{j<d} r_j, q_d = x_d/10; P(2 ≤ d* ≤ 10) = 1 − q₁ − ∏_{d=1}^{10} r_d. |

Checks: recursion vs closed form (01–03); exhaustive cubes, 2¹⁰ + 2¹⁰ per profile and 3¹⁰ on two profiles (03); binary {0,10}¹⁰ count (511/1024), shared-θ (M − x₁)/10, and 11⁴ flat-grid count at D′ = 4 (04). All exact rational arithmetic. Tests: `python3 claims/test_claim_01_enumerate.py` (and 02, 03, `test_claim_04_measure.py`).

## What the claims establish

That the pinned model's arithmetic is what we say it is: the closed forms, the cell decomposition, and the product-measure formula, verified against enumeration on the pinned grids.

## What they do not establish

- **Nothing empirical.** No data, no agents, no behavior; every parameter is stipulated.
- **The switch rule does all the work.** The switch output s − ½ is hard-coded below the status quo; R3 makes it the only route below s; the comparator never inverts. So "inversion" is definitional once the threshold fires — the depth bound, the cell structure and the measure are the actual content.
- **They are arithmetic consistency checks.** Each agrees with its own definitions. A failure would have been an implementation bug, not evidence about the world.
- **No paper is visible from here.** What would be needed: non-toy behavior (strategic agents, noise, heterogeneous preferences under equilibrium), a surprise from the mechanism comparison (threshold vs. lying vs. selection), or an empirical test.

## If reopened

First step: reopen decision D1 (the project brief's "smallest mechanism" question) — compare threshold, lying (adverse misreporting; heavier oracle: backward induction on small chains), and selection (endogenous intermediaries). Otherwise the direction stays parked.
