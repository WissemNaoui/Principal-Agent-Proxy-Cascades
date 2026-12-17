# Claim 01: pinned specification (confirmed; see section 8 for final pins)

Status: decisions D1 and D2 and the parameters in section 8 are confirmed by the user. Sections 4 and 6 are superseded by section 8 where they differ; they are kept for history only. The enumeration in section 9 has been run.

## 1. Decisions (confirmed)

- **D1 (mechanism): threshold rule.** The one-liner's "snap to the opposite side" is a discontinuity, and a threshold is the cheapest rule with one. The scope is narrowed explicitly: the draft's "deterministic, no misreporting, no endogenous selection" becomes "single mechanism = threshold switch". Lying and selection are deferred to the next claim (the "smallest mechanism" comparison).
- **D2 (regime): within-instruction ideals.** Stated ideals lie in [s, a₀]. Affine rules on these ideals never invert (convex-hull lemma), so the mechanism is load-bearing.

## 2. Regime (R1–R3)

- **R1.** For every agent i and layer, the stated ideal ŷ_i ∈ [s, a₀].
- **R2.** The comparator chain (same agents, switch removed) forwards by affine averaging on stated ideals. It attenuates only: δ_d ≥ 0 for all d.
- **R3.** Crossing the threshold switches the agent's output to the downstream true preference y_true < s. This is the capture the stated ideal hides. It is the only route below s, so it is the only route to δ < 0.

## 3. Consistency point

Under R1–R3, a plain accept/reject with rejection to s gives δ = 0 and never δ < 0. The off-branch must land below s (R3). Without this, δ_{d*} < 0 is unsatisfiable.

## 4. Proposed parameters (SUPERSEDED by section 8; trigger definition below is obsolete)

- s = 0, a₀ = 10, δ₁ > 0 pinned.
- Stated ideals ŷ_i = a₀ for all layers (the maximum allowed by R1).
- Forwarding (comparator): p_d = (1 − λ) p_{d−1} + λ (ŷ − s), with λ = ½, p_0 = 0. Progress p_d = 5, 7.5, 8.75, …, approaching 10.
- **Drift source:** the averaging itself. Progress rises geometrically toward a₀ − s, so a threshold θ < a₀ − s is reached at finite depth.
- ~~**Threshold rule:** at layer d, if p_{d−1} ≥ θ ...~~ OBSOLETE. The trigger is g(x) ≥ θ on the averaged output (section 8). Size c = ½ kept.
- **Threshold grid:** θ ∈ [5, 9] (illustrative), with θ fixed per chain.
- **Depth bound:** D = 10. Depth grid {3, 5, 10}, nested chains.

## 5. Pinned claim (mechanism named plainly)

Under the pinned recursion of section 8 (threshold switch on the averaged output, output s − ½, D = 10, exact rational arithmetic) and regime R1–R3: the set of θ whose first switch lands at depth ≤ 10 is exactly (5, 5115/512]. On that set the first switch depth is d*(θ) = ⌈log₂(10/(10 − θ))⌉ and δ_{d*} = −½ < 0. The comparator (no switch) never has δ < 0.

Honest frame: the sign δ_{d*} = −½ is definitional once the switch fires. The falsifiable content is the depth bound, i.e. which θ are reached by depth 10. The claim pins that interval; it does not discover it.

## 6. Non-triviality caveat (must be read before pinning)

Under section 4 the inversion is almost definitional. Any θ below the drift limit switches at finite depth, and the switch is hard-coded to a negative output. The sign claim therefore cannot fail on its own. What can fail is the depth bound. For θ near a₀ − s, p_d reaches θ only after more than D = 10 layers, so the claim "inversion by depth ≤ 10" holds on a proper subinterval and not on all of [s, a₀]. That bound, and the comparator's non-inversion, are the falsifiable content. The pinned claim should be stated as the depth-bounded interval, not as "inversion occurs".

## 7. Oracle

Superseded by section 8–9: the enumeration was run per section 9 (the θ grid in section 8, depth bound D = 10). The repository contains no Loop 2 artifact to compare against.

## 8. Pins (confirmed by user; supersede sections 4 and 6 where they differ)

- **Recursion (transience):** g(x) = ½x + 5; f(x) = −½ if g(x) ≥ θ, else g(x); x₀ = s = 0; a_d = f(a_{d−1}); δ_d = a_d − s. After a switch, the next layer averages from −½ and may re-trigger. Only the first trigger enters the claim. An absorbing switch is a different claim and is not used.
- **Interval:** θ ∈ (5, 5115/512]. The lower end is open because θ = 5 switches at depth 1 and violates δ₁ > 0. The upper end is closed because the tie rule switches exactly at depth 10 when θ = 5115/512 = 10(1 − 2⁻¹⁰).
- **Closed form:** d*(θ) = ⌈log₂(10/(10 − θ))⌉. θ_max(d) = 10(1 − 2⁻ᵈ): d=3 → 35/4, d=5 → 155/16, d=10 → 5115/512.
- **Inside grid:** {11/2, 6, 7, 8, 9, 19/2, 99/10, 999/100, 5115/512}.
- **Outside probes (claim must fail):** {1999/200 (9.995), 10}. Both give no switch within D = 10, so the bound is violated.
- **Status:** an arithmetic consistency check (the same status as Loop 2). Not evidence about organizations, regulation, or auditing. The falsifiable content is the depth bound, not the sign.

## 9. Result (exact enumeration, `claims/claim-01-enumerate.py`)

- All nine inside-grid points: d* ≤ 10, δ_{d*} = −½ < 0, and d* equals the closed form. Claim holds.
- Both outside probes: no switch by depth 10. Claim fails as predicted.
- Comparator (no switch): δ₁ = 5 and δ_d = 10(1 − 2⁻ᵈ) ≥ 0 throughout. No inversion.
- Run output is reproduced in the script's stdout. Re-run with `python3 claims/claim-01-enumerate.py`.
