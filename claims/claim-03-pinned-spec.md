# Claim 03: per-layer thresholds (pinned spec, draft)

Status: draft on the terms confirmed by the user. Arithmetic consistency check, the same status as claims 01–02. It says nothing about organizations, regulation, or auditing.

## 1. Setup

- Regime and mechanism as claims 01–02 (`claims/claim-01-pinned-spec.md` §1–2, §8; `claims/claim-02-pinned-spec.md` §1–2): threshold switch on the averaged output, output `s − ½` (R3), `D = 10`, exact rational arithmetic.
- `s = 0`, `a₀ = 10`. Stated ideals `ŷ₁, …, ŷ_D ∈ [0, 10]`, fixed per profile (the five claim-02 profiles plus an edge profile `all-zero`).
- **The change vs claim 02:** the scalar threshold `θ` becomes a vector `θ = (θ₁, …, θ_D) ∈ [0, 10]^D`, one threshold per layer. At layer `d` the rule is: fire iff `θ_d ≤ x_d` (switch on `≥`; ties fire).
- Quantifier: per profile, per θ-vector (as in claim 02 §4). No uniform claim over profiles.

## 2. Pre-switch trajectory (unchanged; independent of θ until the first switch)

- `x₀ = 0`; `x_d = ½ x_{d−1} + ½ ŷ_d`; closed form `x_d = 2⁻ᵈ (ŷ₁ + 2ŷ₂ + … + 2ᵈ⁻¹ ŷ_d)`.
- First switch: `d*(θ; ŷ) = min{ d ∈ {1, …, D} : θ_d ≤ x_d }`; `None` if no such `d`. (1)

## 3. Cell structure (the claim)

For fixed `ŷ` and each `d ∈ {2, …, D}`:

    S_d = { θ ∈ [0,10]^D : θ_d ≤ x_d  and  θ_j > x_j for all j < d }.

- **Claim 03.** The θ-vectors whose first switch lands exactly at depth `d` are exactly `S_d`; the set whose first switch lands at some depth in `{2, …, D}` is the disjoint union `⋃_{d=2}^{D} S_d`.
- Partition: `[0,10]^D` is the disjoint union of `S₁ = {θ : θ₁ ≤ x₁}`, the `S_d` (`d = 2, …, D`), and the no-switch cell `N = {θ : θ_j > x_j ∀ j}` (nonempty: `θ_j = 10`, since `x_j < 10` for every finite `j` with `ŷ ≤ 10`).
- Each `S_d` is a nonempty product set. It is full-dimensional when `x_d > 0`. For `all-zero`, `x_d = 0` forces `θ_d = 0`, so `S_d` is a singleton in that coordinate. Nonemptiness holds there too (the `θ_d = 0` witness is exactly the cell). Nothing in the code or the claim relies on interiority.
- Module dependency: `claim-03-enumerate.py` imports `claim-02-enumerate.py` by filename from the same directory. Keep these filenames stable if the claims are ever renumbered.
- The depth-1 cell `S₁` is excluded by the `d* ≥ 2` convention carried from claim 02 (claim 02 fixed the lower clause as `d* ≥ 2`, not `δ₁ > 0`).

## 4. Attainable depths (the structural consequence)

- **Every depth `d ∈ {2, …, D}` is attainable for every profile, record or not.** Witness: `θ_d = 0`, `θ_j = 10` for `j ≠ d` (since `10 > x_j` and `0 ≤ x_d`).
- This is the break from claim 02: with a scalar θ, attainable first-switch depths were exactly the strict records of `(x_d)`, and the switch-by-D set was `(x₁, M]`. Per-layer θ removes the sharing. Example: `spike-d1` had an empty scalar switch-by-D set (`M = x₁ = 5`); it now attains depth 3 with `θ = (10, 10, 0, 10, …, 10)`. Example: `alternating` has records `{3, 5, 7, 9}`; depth 4 is now attained by `θ = (10, 10, 10, 0, 10, …, 10)`.
- Scalar restriction cross-check: setting `θ₁ = … = θ_D = θ` must reproduce claim 02: `d*(θ) = min{ d : x_d ≥ θ }`; switch-by-D set `(x₁, M]`, `M = max_{d≤D} x_d`.

## 5. Pinned grid

Profiles: all-10; spike-d1; spike-mid-d5; increasing; alternating; all-zero.

Per profile:

1. For each `d ∈ {2, …, D}`:
   - **interior:** `θ_j = x_j + 1/1000` for `j < d`, `θ_d = 0`, `θ_j = 10` for `j > d` → predicted `d* = d`;
   - **boundary (tie):** `θ_d = x_d`, `θ_j = 10` for `j ≠ d` → predicted `d* = d`;
   - **just above:** `θ_d = x_d + 1/1000`, `θ_j = 10` for `j ≠ d` → predicted `None`.
2. **Multi-eligible:** for every pair `d₁ < d₂` in `{2, …, D}`: `θ_{d₁} = θ_{d₂} = 0`, others 10 → predicted `d* = d₁`.
3. **No-trigger:** `θ_j = 10` for all `j` → `None`.
4. **Scalar cross-check:** `θ_d = θ` for all `d`, with `θ` from claim 02's per-profile θ grid (inside `(x₁, M]`) and the outside probe `M + 1/1000`; predicted first-switch depths as in claim 02.
5. **Exhaustive cubes, per profile:**
   - `{0, 10}^D` (2¹⁰ vectors): predicted `d* = min{ j : θ_j = 0 }`, `None` if none;
   - `{x_j, 10}^D` (2¹⁰ vectors): predicted `d* = min{ j : θ_j = x_j }`, `None` if none (exercises the tie rule at every subset);
   - `{0, x_j, 10}^D` (3¹⁰ vectors) on `alternating` and `spike-d1`: predicted `d* = min{ j : θ_j ≤ x_j }`.

## 6. Falsifier (single node)

Any `(profile, θ)` grid node where any of the following holds:
- the recursion's first switch depth ≠ `min{ d : θ_d ≤ x_d }`;
- a vector constructed in `S_d` (§3) first-switches at another depth;
- some `d ∈ {2, …, D}` has no witness in the grid (attainability fails);
- the scalar-restriction cross-check disagrees with claim 02's `d*(θ) = min{ d : x_d ≥ θ }`.

## 7. Oracle

`claims/claim-03-enumerate.py` (exact rationals), tests in `claims/test_claim_03_enumerate.py`. Run: `python3 claims/test_claim_03_enumerate.py`.

## 8. Result

Run: `python3 claims/claim-03-enumerate.py`. No mismatch on any profile.

- Every depth `d ∈ {2, …, 10}` is attained for all six profiles. The witnesses from §4 and §5 match the recursion and the cell formula.
- Pairs (36 per profile), scalar cross-checks, and exhaustive cubes all match. Cube sizes: 2¹⁰ + 2¹⁰ per profile, and 3¹⁰ on `alternating` and `spike-d1`.
- Scalar restriction reproduces claim 02 on every grid point.
- Depth 1 is attainable per-layer (`θ₁ ≤ x₁`) and appears in the cube checks as a predicted value. It is excluded from the claimed cells by the `d* ≥ 2` convention.

## 9. Implementation notes

- Functions: `xs_of(yhat)` (closed form, via claim 02's `trajectory`), `recursion_first_switch_vec(yhat, theta)` (iterate `x = x/2 + yhat[d-1]/2`, return first `d` with `theta[d-1] <= x`), `cell_first_switch(xs, theta)` (`min{j : theta_j <= x_j}`, else `None`), `profiles()` (six names above).
- Tests: plain-runner style like claim 02 (no pytest required). They assert every §5 item, that every depth 2–10 is attainable, and that there is no mismatch anywhere.

Sanity notes for the run: `x_j + 1/1000 ≤ 10` holds on all profiles (max x_j is all-10 at j=10: 5115/512 ≈ 9.99; the assertion is in the code), so the boundary and interior witnesses stay in the domain. Two cross-checks confirm that the record restriction died with the shared scalar: `alternating` has records `{3, 5, 7, 9}` under claim 02 but depths 2–10 are all attainable here, and `spike-d1` goes from an empty scalar set to all nine depths 2–10 attainable.
