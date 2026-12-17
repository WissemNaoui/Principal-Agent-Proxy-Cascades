# Claim 02: heterogeneous stated ideals (pinned spec, draft)

Status: draft on the terms confirmed by the user. Arithmetic consistency check, the same status as claim 01. It says nothing about organizations, regulation, or auditing.

## 1. Setup

- Regime and mechanism as claim 01 (`claims/claim-01-pinned-spec.md`, sections 1–2, 8): threshold switch on the averaged output, output s − ½ (R3), transience after a switch, D = 10, exact rational arithmetic.
- s = 0, a₀ = 10. Stated ideals ŷ₁, …, ŷ_D ∈ [s, a₀] = [0, 10] (R1), now varying by layer. Claim 01 is the special case ŷ ≡ 10.

## 2. Pre-switch trajectory

- x₀ = 0, x_d = ½ x_{d−1} + ½ ŷ_d.
- Closed form: x_d = 2⁻ᵈ (ŷ₁ + 2ŷ₂ + 4ŷ₃ + … + 2ᵈ⁻¹ ŷ_d). Recency-weighted. The closed form is used as an independent check in code.
- Trigger on the pre-clamp value: d*(θ; ŷ) = min{ d ≤ D : x_d ≥ θ }.

## 3. Consequences (proved by the closed form, checked in code)

- x_d is not monotone in d: x_d − x_{d−1} = ½(ŷ_d − x_{d−1}).
- Switch-by-D set: for θ > x₁ (so no switch at depth 1, i.e. d* ≥ 2), a switch occurs by depth D iff θ ≤ M(ŷ) = max_{d≤D} x_d. The set is (x₁, M(ŷ)]. It is empty when M = x₁. The lower clause is stated as d* ≥ 2, not δ₁ > 0: with ŷ₁ = 0, x₁ = 0 and δ₁ = 0, so δ₁ > 0 cannot be carried over from claim 01.
- Attainable first-switch depths are exactly the strict records of the trajectory: d with x_d > max_{1≤j<d} x_j. Each strict record is attained at θ = x_d. A non-record depth never appears as d*.

## 4. Quantifier (per-profile)

For each profile ŷ in the pinned grid, the claim is the per-profile formula: the set of θ whose first switch lands by D is exactly (x₁(ŷ), M(ŷ)], with d* given by §2. No uniform or worst-case bound is claimed. A worst-case statement over the full box is vacuous (ŷ ≡ 0 never moves). With a floor ŷᵢ ≥ m it reduces to a one-number corollary (5, m(1 − 2⁻ᴰ)] for the all-m profile and buys nothing for the claim.

## 5. Pinned grid (length-D profiles, values in [0, 10])

- all-10
- spike-d1: (10, 0, …, 0)
- spike-mid-d5: 10 at d = 5, zeros elsewhere
- increasing: ŷᵢ = i
- alternating: 10, 0, 10, 0, … starting at d = 1
- θ grid per profile: x₁ + (M − x₁)·k/4 for k = 1..4 (M included), every strict-record value x_d, and the just-above-M probe M + 1/1000.

## 6. Falsifier (single node)

Any (profile, θ) node where any of the following holds:
- the recursion's first switch depth ≠ min{d : x_d ≥ θ} (closed form);
- a non-record depth appears as d*;
- the switch-by-D set ≠ (x₁, M].

Edge case: spike-d1 has M = x₁ = 5, so the interval is empty. The falsifier is any θ in it.

## 7. Oracle

`claims/claim-02-enumerate.py` (exact rationals, recursion vs closed form), tests in `claims/test_claim_02_enumerate.py`. Run: `python3 claims/test_claim_02_enumerate.py`.

## 8. Result

All five profiles pass: recursion and closed form agree at every grid point. Every outside probe switches nowhere by D. Records match the switch depths. Empty interval for spike-d1, as predicted.
