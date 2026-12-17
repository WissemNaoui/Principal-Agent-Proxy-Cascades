# Claim 04: measure of the switch-by-D set under iid uniform thresholds (pinned spec, draft)

Status: draft on the terms confirmed by the user. Arithmetic consistency check, the same status as claims 01–03. It says nothing about organizations, regulation, or auditing.

## 1. Setup

- Regime and mechanism as claim 03 (`claims/claim-03-pinned-spec.md` §1–3): `s = 0`, `a₀ = 10`, `D = 10`, six profiles (claim-03 §5), pre-switch trajectory `x_d = 2⁻ᵈ (ŷ₁ + 2ŷ₂ + … + 2ᵈ⁻¹ ŷ_d)` (claim-02 §2), threshold vector `θ ∈ [0,10]^D`, layer `d` fires iff `θ_d ≤ x_d`, `d*(θ) = min{ d ∈ 1..D : θ_d ≤ x_d }`, `None` if none.
- Convention carried from claims 02–03: the claimed event is `d* ∈ {2, …, D}`; the depth-1 cell is reported separately and is not part of the claim.
- **New pin — distribution.** θ₁, …, θ_D independent, each Uniform[0,10]; product uniform measure on [0,10]^D. Under this measure ties `θ_d = x_d` have probability 0; the `≥` tie rule is used in the discrete checks only.
- Quantifier: per profile (as claim 02 §4). No statement across profiles.

## 2. Marginals

For a profile with trajectory `x₁, …, x_D`:

    q_d = P(θ_d ≤ x_d) = x_d / 10,   r_d = 1 − q_d = (10 − x_d)/10,   d = 1..D.

All rational, since `x_d` is rational.

## 3. Claim (per profile)

Independence across coordinates gives, for `d = 1, …, D`:

    P(d* = d) = q_d · ∏_{j<d} r_j.

Telescoping product:

    P(d* ≤ D)     = 1 − ∏_{d=1}^D r_d
    P(2 ≤ d* ≤ D) = 1 − q₁ − ∏_{d=1}^D r_d
    P(d* = 1)     = q₁
    P(no switch)  = ∏_{d=1}^D r_d

Partition: `Σ_{d=1}^{D} P(d* = d) + P(no switch) = 1`.

## 4. Spot values (exact)

- all-10: `q_d = 1 − 2⁻ᵈ`, `r_d = 2⁻ᵈ`, `∏ r_d = 2⁻⁵⁵`; `P(2 ≤ d* ≤ D) = 1/2 − 2⁻⁵⁵`.
- all-zero: `q_d = 0`, `r_d = 1`; `P(2 ≤ d* ≤ D) = 0`, `P(no switch) = 1`.
- spike-d1: `q_d = 2⁻ᵈ`, `r_d = 1 − 2⁻ᵈ`; `P(2 ≤ d* ≤ D) = 1/2 − ∏_{d=1}^{10}(1 − 2⁻ᵈ)` (partial product ≈ 0.289070).
- spike-mid-d5: `q₁ = q₂ = q₃ = q₄ = 0`; `P(2 ≤ d* ≤ D) = 1 − ∏_{d=5}^{10} r_d` (= 1481957/2097152 ≈ 0.706652).
- increasing, alternating: computed by the script.

## 5. Falsifier (single node)

Any of:
- a profile where any probability in §3 is outside [0,1], or the partition sum is not 1;
- the binary check (§6.3) where the counted fraction of the 2¹⁰ vectors differs from the formula specialized to that support;
- the small-D flat-grid check (§6.5) where the count and the product formula disagree;
- the shared-θ check (§6.4) where the formula differs from `(M − x₁)/10` (claim 02's interval measure, `M = max_{d≤D} x_d`).

## 6. Checks (oracle)

`claims/claim-04-measure.py` (exact rationals), tests `claims/test_claim_04_measure.py`.

1. **Formula.** `q_d`, `r_d`, `P(d* = d)` for all six profiles and all d; total and partition.
2. **Partition.** Sum = 1; each probability in [0,1]; every `r_d ∈ (0,1]`.
3. **Binary exhaustive.** `θ_d ∈ {0, 10}` iid equiprobable: 2¹⁰ = 1024 vectors. On this support `q_d = 1/2` for every d and profile (0 ≤ x_d always; 10 ≤ x_d never, since x_d < 10). The formula predicts `P(d* = d) = 2⁻ᵈ`, `P(2 ≤ d* ≤ D) = 511/1024`, `P(no switch) = 2⁻¹⁰`. Count the 1024 vectors.
4. **Shared-θ (diagonal) cross-check.** One `θ ~ U[0,10]`, `θ_d ≡ θ`. Then `P(2 ≤ d* ≤ D) = (M − x₁)/10` with `M = max_{d≤D} x_d` — claim 02's interval `(x₁, M]`, measured. Check per profile (zero when `M = x₁`: spike-d1, all-zero). Implemented as an exact piecewise-length sum over depths, not just the closed form.
5. **Small-D flat grid.** `D′ = 4`, each `θ_d` uniform on `{0, 1, …, 10}` (11 values): 11⁴ = 14,641 vectors. Count first-hit depths; compare with the product formula with `q_d = #{g ∈ {0,…,10} : g ≤ x_d}/11` for `d = 1..4`.

## 7. Pinned grid (profiles)

Same six as claim 03 §5: all-10; spike-d1; spike-mid-d5; increasing; alternating; all-zero.

## 8. Result

Run: `python3 claims/claim-04-measure.py` — all checks passed on all six profiles.

| profile | P(d* = 1) | P(2 ≤ d* ≤ 10) | P(no switch) | shared θ, (M−x₁)/10 |
|---|---|---|---|---|
| all-10 | 1/2 | 1/2 − 2⁻⁵⁵ | 2⁻⁵⁵ | 511/1024 |
| spike-d1 | 1/2 | ≈ 0.210930 | ≈ 0.289070 | 0 |
| spike-mid-d5 | 0 | 1481957/2097152 ≈ 0.706652 | 615195/2097152 | 1/2 |
| increasing | 1/20 | ≈ 0.949677 | ≈ 0.000323 | 1741/2048 |
| alternating | 1/2 | ≈ 0.498884 | ≈ 0.001116 | 85/512 |
| all-zero | 0 | 0 | 1 | 0 |

- Binary `{0,10}^10` (1024 vectors): counts give `P(d* = d) = 2⁻ᵈ`, `P(2 ≤ d* ≤ 10) = 511/1024`, `P(no switch) = 2⁻¹⁰` on every profile.
- Flat grid `D′ = 4`, `{0..10}` (14,641 vectors per profile): counts match the product formula exactly on all six profiles.
- The spot values in §4 match the script's exact output.

## 9. Rejected alternatives (documented)

- **Uniform over a finite grid at D = 10.** 21¹⁰ ≈ 1.7×10¹³ vectors — not enumerable; coarse grids give arbitrary numbers. Finite supports are kept as exhaustive checks only (§6.3, §6.5).
- **Shared scalar θ across layers.** Reduces to claim 02's interval and gives `(M − x₁)/10`; kept as a cross-check (§6.4).
- **Tuned per-layer probabilities `p_d`.** Extra free parameters with no motivation.

## 10. Notes

- The sanity point from the pinning: the binary check's 511/1024 equals all-10's shared-θ value by coincidence (M = 10(1−2⁻¹⁰)). spike-d1 separates them (binary 511/1024 vs shared 0).
- The product formula is verified exactly only at D′ = 4 by enumeration (§6.5); at D = 10 it is a closed-form consequence of independence, not a brute-force count, because the continuous space cannot be enumerated.
- Module dependencies: `claim-04-measure.py` imports `claim-02-enumerate.py` and `claim-03-enumerate.py` by filename from the same directory. Keep these filenames stable if the claims are renumbered.
