# Claim 01 — gloss review against the one-liner (pre-pin)

**Anchors.** One-liner = the project brief supplied 2026-12-17 (chain of delegation, telephone intuition, two masters, dilute-or-invert, smallest mechanism, why-care). Repo contains only the README title at `e6ab542` — no pinned model, no Loop 2 artifacts. Everything below checks the draft gloss against the one-liner text plus internal consistency.

---

## 0. Verdict

The gloss tracks the one-liner well on structure (chain, two masters with the auditor/manager/regulator examples, dilution-vs-inversion, the mechanism question, the stakes) and correctly picks **sign inversion** as "nontrivial" — the one-liner says "snap to the opposite side… the reverse… not a weak copy" and "invert", so the alternatives (a)–(c) in the flags can be closed: they are not what the one-liner claims.

Three things must change before pinning:

1. **Reference-point error (headline).** Under the one-liner's semantics, `sign(a − a₀)` cannot distinguish "weak copy" from "reverse". The deviation must be measured from the instruction baseline (status quo `s`), not from the ideal point `a₀`. As written, the draft's falsifier would report attenuation-only *while inversion is occurring* — the oracle would be blind to the phenomenon.
2. **Scope silently bans two of the three mechanisms the one-liner names** ("a threshold, a temptation to lie, the way the middle is chosen"). Must be an explicit narrowing or an amended scope.
3. **The falsifier cannot bite an unbounded existential.** Pin a depth bound `D` and grid the claimed parameter range.

Plus: baseline restated (sign-invariance, not monotonicity), a regime pin so the mechanism is load-bearing, and the quantifier *form* fixed before pinning.

---

## 1. Fidelity check (gloss vs one-liner)

| # | One-liner | Gloss | Verdict |
|---|-----------|-------|---------|
| 1 | "three, five, ten links deep" | finite chain, `d* ≥ 2` | ✓ with gap: no upper bound. Pin `D ≤ 10` (grid {3, 5, 10}). |
| 2 | telephone: "a bland version… roughly right direction" | trivial baseline: weighted average, deviation monotone, never changes direction | ✓ direction-preservation correctly identified. ✗ "monotone" is overreach — not in the one-liner and false in general (C2). Property to beat: **sign-invariance**. |
| 3 | "two masters: the one who appointed them, and the people they're meant to handle" | upstream delegator + downstream constituency | ✓ faithful. The gloss *adds* "whose preferred action sits on the other side" — interpretive, load-bearing; pin the divide (recommend: other side of `a₀`, i.e. `yᵢ < a₀`; see C1/R2). |
| 4 | "bend — and past some depth snap to the opposite side… reverse… not a weak copy"; "dilute… or… invert" | nontrivial = sign change at finite depth | ✓ exact match. Sign flip is *the* one-liner phenomenon. Flags item (a)(b)(c): **closed** — not claimed by the one-liner. |
| 5 | "what's the smallest mechanism — a threshold, a temptation to lie, the way the middle is chosen" | boundary question → next claim; scope bans lying & selection | ✗ conflict: scope removes 2 of 3 named mechanisms, and contradicts the draft's own flag (strategic reporting). Must be explicit (C3). |
| 6 | "why anyone should care… standard advice is wrong" | absent | ✗ missing — add the stakes clause; it also gives the falsifier its meaning (falsification restores the standard advice). |

---

## 2. Corrections (ordered by severity)

### C1 — Reference-point error (headline)

**Lemma (side-blindness).** Let `a₀` be P's ideal, `s` the status quo, and suppose P asks to move the action from `s` toward `a₀`. The weak-copy outcome (`a ∈ (s, a₀)` — moved in P's direction, stopped short) and the reversed outcome (`a` beyond `s`, away from `a₀`) are *always on the same side of `a₀`*: both the status quo and any reversal lie on the same side of the ideal. (Symmetric for down-instructions.) Therefore

> `sign(a − a₀)` cannot distinguish "weak copy" from "reverse".

The draft's claim — "the deviation is on the opposite side of **P's ideal** from where it was at depth 1" — does not express the one-liner's phenomenon in the canonical examples. Regulator asked to tighten (`a₀` above current rules `s`): a weak copy is a small tightening (below `a₀`, above `s`); capture delivers laxity (below `s`) — *same sign relative to `a₀`*. The draft's falsifier, run on the correct phenomenon, would find same-sign at every depth and conclude attenuation-only while inversion is occurring.

The one-liner's own logic confirms the baseline reading: "snap to the opposite side, **so** the outcome is the reverse of what the top asked for" — opposite side *of the baseline* is what makes the outcome a reversal of the ask. Overshooting past `a₀` is not "reverse of what the top asked for"; it is too much of it.

**Fix.** Measure signed progress from the instruction baseline:

- `δ_d = σ · (a_d − s)`, where `σ = sgn(a₀ − s)` is the direction P asked for.
- Telephone intuition = `δ > 0`, shrinking (weak copy).
- Inversion = `δ_{d*} < 0` — the outcome has moved past the status quo in the direction P opposed.
- "Opposite side from depth 1" becomes "opposite side of the status quo", with `δ₁ > 0` pinned in the family (C7).

**Rejected alternative (documented):** read `a₀ ≡ s` (P asks to *maintain* the status quo), which makes the `a₀`-reference work. The one-liner's examples are change-instructions ("tighten", "cut"), not maintain-instructions; adopting this reading abandons them.

### C2 — Trivial baseline misstated

The weighted-average baseline guarantees **sign-invariance**, not monotonicity.

- "Never changes direction": true under the side condition (all pull points on the instruction side of the reference — see C3).
- "Monotone in depth": false. Counterexample, `s = 0, a₀ = 10, λ = ½`, ideals `y = 4, 1, 9`: outcomes `7, 4, 6.5`; deviation from `a₀` is `−3, −6, −3.5` — magnitude grows then shrinks. Direction preserved throughout (all `y ∈ [0, 10]`).
- "Or is loyal to the upstream": deviation converges to 0, not monotone growth.

The one-liner only claims "weakens… roughly right direction" = sign-invariance. That is the property the claim must beat; drop "monotone".

### C3 — Trap lemma (promote to a theorem of the writeup)

**Lemma.** In any recursion `aᵢ = (1−λᵢ)aᵢ₋₁ + λᵢ yᵢ` with `λᵢ ∈ [0,1]` (including depth-dependent weights), `a_d` is a convex combination of `a₀, y₁, …, y_d`. Hence the deviation from *any* reference is the matching weighted mean, and its sign can change only because pull points straddle the reference.

Two consequences that structure the whole claim:

1. **If every pull point lies on the instruction side of the baseline** (`yⱼ ∈ [s, a₀]` — both masters want a move in P's direction, different magnitudes), affine rules provably never invert. This *is* the one-liner's telephone intuition: pin it as the baseline theorem.
2. **If some `yⱼ < s`** (true capture), affine averaging inverts for any persistent `λ` bounded away from 0 — *trivially true*. This route must not be the claim's family.

**Ingredient triage (updated with the one-liner's menu):**

| Ingredient | Verdict |
|---|---|
| Threshold rule | ✓ named by the one-liner, "snap" imagery, in scope, cheapest oracle |
| Temptation to lie | ✓ named by the one-liner ✗ **banned by draft scope** |
| Way the middle is chosen | ✓ named by the one-liner ✗ **banned by draft scope** |
| Heterogeneous downstream ideals alone | ✗ = consequence 2 — the trivial route |
| Depth-dependent weights | ✗ dead. Record for completeness: even under the rejected `a₀`-reference, constant-`λ` flip of `a − a₀` with homogeneous `y` requires `λ > 2` (`δᵢ = c(1−(1−λ)ⁱ)`; parity flip iff `(1−λ)ⁱ > 1`); `λ ∈ [0,2]` never flips. |

**Scope vs one-liner:** the draft bans two of three named mechanisms — a silent narrowing. Make it explicit or amend the scope. This also resolves the draft's internal conflict (its own flag proposed "strategic reporting", which the one-liner sanctions and the scope forbids).

### C4 — Regime pin, so the mechanism is load-bearing

Without a regime pin the claim is degenerate either way: affine + within-side ideals → never inverts (trivially false); affine + capture-side ideals → inverts automatically (trivially true). The nontrivial middle:

> **Pin all stated principal ideals to the instruction side of the baseline (`∈ [s, a₀]`) and the per-layer rule to a non-affine mechanism. In this family, no mechanism → no inversion (C3.1); inversion, if it occurs, was manufactured by the mechanism.**

This also answers the one-liner's "smallest mechanism" question honestly: the mechanism is provably necessary, not decorative. (Alternative regime — true capture ideals — documented: would require re-strengthening to bounded-depth/uniform quantifiers to dodge triviality; weaker design.)

### C5 — The falsifier must be able to bite

An existential-over-depth claim is not falsifiable by a finite grid. Fixes:

- **Pin `d* ≤ D`** — recommend `D = 10`, the one-liner's own "three, five, ten links"; grid depths × the claimed parameter range (not depths alone).
- **Falsifier restated:** exact-arithmetic enumeration of every (depth ≤ D × parameter) node of the pinned family; if `δ_d > 0` at every node, the cascade is attenuation-only and the "nontrivial if cross-pressured" clause has nothing to stand on — and the standard "more layers = more diluted" advice survives (the stakes clause).
- **Tie rule:** pre-decide how `δ_d = 0` counts (touch ≠ sign change, but a touch inside the claimed range weakens the claim — recommend: count as failure).
- **Nestedness:** pin that the depth-`d` chain extends the depth-`(d−1)` chain (same agents, same ideals, same rule), so `{a_d}` is one sequence, not per-length independent draws.

### C6 — Quantifier: fix the *form* now, the values after pinning

The draft is right that the quantifier cannot be finalized pre-pin. What can be fixed now is its shape, so the falsifier's grid has something to cover:

> ∃ a threshold `θ*` in the pinned mechanism such that ∀`θ` on the claimed side of `θ*`, inversion occurs at some `d*(θ) ≤ D` — an interval of positive measure, not a point existence.

### C7 — Depth-1 reference and `δ₁ ≠ 0`

`δ₀ = 0` by construction, so depth 1 is the earliest valid reference ✓. But the family must guarantee `δ₁ > 0` (depth 1 sits in the weak-copy regime); otherwise "opposite side from depth 1" is vacuous or mis-narrated. Alternative formulation `∃ d < d' ≤ D : δ_d · δ_{d'} < 0` is more robust (handles `δ₁ = 0`) but loses the "from depth 1" narrative — keep the narrative form, pin `δ₁ > 0`.

### C8 — Mythology rule, internal tension

The rule says "names the mechanism plainly"; the example ("sign reversal at finite depth") names the *phenomenon*. Once pinned, the claim names the ingredient, e.g. "under a threshold acceptance rule, …inverts at depth ≤ 10". The one-liner supports plain naming ("what's the smallest mechanism — a threshold, a temptation to lie, …").

### C9 — Scope-line audit

- "no strategic misreporting beyond the choice itself" vs the one-liner's "temptation to lie" — decision D1.
- "no endogenous selection of intermediaries" vs "the way the middle is chosen" — decision D1.
- Single issue, 1-D action space, deterministic, finite, no learning — fine as pinning choices; consistent with "smallest model" in the one-liner.

---

## 3. Corrected gloss (v2 — pin-ready skeleton)

**Reading.** A chain P → A₁ → … → A_d. Each Aᵢ answers to two masters: the upstream appointer, and the downstream constituency it is meant to handle, whose preferred action sits on the other side of `a₀` [PIN: divide = `a₀`; `yᵢ < a₀`]. Cascade = what happens to P's requested change as it passes down. Nontrivial = **inversion**: the outcome crosses the instruction baseline `s` to the opposite side of what P asked for — "the reverse… not a weak copy" (one-liner). Measured as `δ_d = σ(a_d − s)` (C1).

**Trivial baseline (what the claim must beat).** Affine/attenuation rules with all stated ideals on the instruction side of `s`: `δ_d > 0` at every depth — sign-invariant, magnitude not necessarily monotone (C2). Theorem C3.1. This is the telephone intuition, made provable.

**Claim.** In a chain of length up to `D = [PIN: 10]`, where every intermediary is cross-pressured between its appointer and a downstream constituency whose stated preference, though on the other side of `a₀`, remains on the instruction side of the baseline [PIN: regime R — C4], and where the per-layer rule is [PIN: mechanism M — D1], signed progress satisfies `δ₁ > 0` and `δ_{d*} < 0` for some `d* ≤ D`, for all mechanism parameters `θ ∈ [PIN: claimed range]` [form per C6].

**Falsifier.** Exact-arithmetic enumeration of every (depth ≤ D × parameter) node of the pinned family: all `δ > 0` (ties logged per C5) ⇒ attenuation-only; the "nontrivial if cross-pressured" clause has nothing to stand on, and the standard advice survives.

**Boundary → next claim.** Sharpened by C4: in the pinned family, inversion *implies* the mechanism did it. The next claim is minimality across the one-liner's menu — threshold vs temptation to lie vs way the middle is chosen — i.e. the one-liner's "smallest mechanism" question proper.

**Flags (updated).** Linear-average trap → promoted to baseline theorem + excluded routes (C3). "Nontrivial not in the one-liner" → **closed**: the one-liner says "invert", "snap… opposite side", "reverse… not a weak copy". Scope-vs-menu → open decision D1. Mythology → per C8.

**Stakes (new, from the one-liner).** "More layers means more diluted" is the standard argument in organizations, regulation, auditing. If the pinned family attenuates only, that advice stands; if it can invert, the standard advice is wrong.

---

## 4. Blocking decisions before pinning

- **D1 — mechanism:** threshold / temptation to lie / way the middle is chosen (the one-liner's menu). The scope clause follows the pick.
- **D2 — regime:** within-instruction ideals (recommended — mechanism load-bearing, C4) vs true-capture ideals (affine-trivial; would need bounded-depth quantifiers).
- **D3 — depth bound `D` and grid:** {3, 5, 10} suggested, `D = 10`.
- ~~D0 — one-liner text~~: resolved (supplied 2026-12-17).

## 5. Oracle

Exact arithmetic on small chains remains the right call, and matches "build the smallest model and check": threshold → rational-parameter enumeration (trivial); selection → same; lying → backward induction on small chains, still exact but heavier — another argument for threshold first. Note: no Loop 2 artifact exists in this repo; if Loop 2 is an external protocol, cite it there. The repo currently holds only the README title.
