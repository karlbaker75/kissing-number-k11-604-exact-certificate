# An exact certificate for the kissing number record K(11) ≥ 604

**Date of certification:** 6 July 2026
**Files:** `einstein604-d11-N604.json` (the certificate), `verify_einstein604.py` (an independent checker)
**Claim:** the current world-record lower bound for the kissing number in dimension 11 — 604, discovered numerically by Bianchi, Kwon, Pappu and Zou (arXiv:2606.10402, June 2026) — is **exactly correct**, proven in exact arithmetic with no floating-point step anywhere in the verification. To our knowledge this is the first fully symbolic certificate of that record.

---

## For the general reader

### The problem

Take a ball — a perfectly round sphere. How many identical balls can you arrange around it so that every one of them touches the central ball, and none of them overlap? In three dimensions the answer is 12, a fact argued over by Isaac Newton and David Gregory in 1694 and only settled with a proof in 1953. Mathematicians ask the same question in higher dimensions — abstract spaces with 4, 5, 11, 24 coordinates instead of 3 — where "spheres" still make perfect mathematical sense even though we can't picture them. The answer in each dimension is called the **kissing number** (the balls "kiss" the one in the middle).

For most dimensions nobody knows the exact answer. In dimension 11, the subject of this folder, the true value is somewhere between 604 and 868. The lower end of that range moves whenever someone exhibits a concrete arrangement of touching spheres bigger than any known before. The current record — 604 spheres — was found in June 2026 by an AI search system, and it beat a record that had stood via three earlier improvements (592 → 593 → 594) in a matter of months.

### What this folder contains, and why it matters

There is a subtlety in how such records are checked. The systems that discover these arrangements work with decimal approximations — extremely precise ones, dozens of digits — but an approximation is still an approximation. The geometric condition at the heart of the problem ("these two spheres touch but do not overlap") sits exactly on a knife edge: many pairs of spheres in the record arrangement touch *exactly*, and no finite amount of decimal precision can, by itself, distinguish "exactly touching" from "overlapping by an amount too small to see". In this particular arrangement there are **19,704 pairs of spheres in exact contact** — 19,704 knife edges.

This folder contains a proof that removes the knife edge entirely. The 604 sphere positions are written down not as decimals but as exact symbolic quantities (fractions and multiples of √2), and every one of the 182,106 conditions that must hold — every pair of spheres — has been checked with whole-number arithmetic, the kind that is either right or wrong with nothing in between. The check was then repeated by a second, completely independent program written in a different language, sharing no code with the first. Both agree on everything, down to the count of exactly-touching pairs.

In short: **the dimension-11 kissing record of 604 is not just numerically convincing — it is now a certainty.** Anyone with a computer can re-run the enclosed 40-line checking script and confirm it for themselves in under a minute, without trusting us or the software that produced the certificate.

### What this is not

This does not raise the record to 605 — that search is ongoing, and this certificate is its foundation. It also does not say 604 is the best possible; the true kissing number of dimension 11 may be higher, and proving *that* would be a different kind of result.

---

## For mathematicians

### Statement

The file `einstein604-d11-N604.json` exhibits 604 vectors in ℝ¹¹ with coordinates in ℚ(√2), each of squared norm exactly 4, such that every distinct pair p, q satisfies ⟨p, q⟩ ≤ 2 (equivalently: pairwise angular separation ≥ 60°, so the normalised vectors witness K(11) ≥ 604). The verification is exact: after scaling by 3 every coordinate lies in ℤ[√2], and every norm and inner-product comparison reduces to integer inequalities (a + b√2 ≤ c ⇔ a sign-case split and one integer comparison of squares). No floating-point quantity participates in any certifying step.

The configuration is the record construction of Bianchi, Kwon, Pappu and Zou (arXiv:2606.10402, Appendix B), which was discovered numerically and published in closed form **without an exact certificate and with one datum omitted** (see below). The contributions of this artifact are:

1. an independent regeneration of the configuration as an exact object over ℚ(√2);
2. a reconstruction of the omitted combinatorial datum, with the selection rule that forces it;
3. a machine-checked exact certificate, plus a second, independent integer-only checker;
4. the exact tight-pair statistics (the contact graph), which decimal verification cannot produce.

### The construction (self-contained)

Coordinates are indexed 0–10. Fix the four disjoint pairs P₀ = {0,6}, P₁ = {1,4}, P₂ = {2,5}, P₃ = {3,7} (covering positions 0–7), and the orthonormal frame embedded in coordinates (8,9,10):

    u₁ = (2,1,2)/3,   u₂ = (2,−2,−1)/3,   u₃ = (1,2,−2)/3

(the rows of a rational rotation of ℝ³). The 604 vectors, all of squared norm 4:

- **Backbone ℬ (496 integer vectors, a subset of D₁₁):**
  - 16 axis vectors ±2eᵢ, i = 0..7;
  - 480 support vectors: for each of 30 four-element supports, all 2⁴ sign patterns of (±1, ±1, ±1, ±1). The supports are the 6 pair-unions Pᵢ ∪ Pⱼ (i < j) and 24 layered supports T ∪ {k}, k ∈ {8,9,10}, with T ⊂ {0..7} a triple meeting each Pᵢ in at most one element.
- **ℰ₁ (96):** ±eₐ ± e_b ± √2·uⱼ for (a,b) ∈ {P₀..P₃}, j ∈ {1,2,3}, signs independent.
- **ℰ₂ (12):** √2(±uᵢ ± uⱼ), 1 ≤ i < j ≤ 3, signs independent.

**The reconstructed datum.** Appendix B of arXiv:2606.10402 does not specify which 8 triples form each layer. The kissing condition forces the rule: two supports may share at most 2 positions (three shared positions admit a sign pattern with inner product 3 > 2), hence **within a layer any two triples share at most one position, and all 24 triples are distinct**; all other pair types are safe automatically. A backtracking search over the 32 admissible triples yields valid families; the certificate uses:

    k = 8 : {1,2,3} {4,5,7} {0,3,5} {2,6,7} {3,4,6} {0,1,7} {0,2,4} {1,5,6}
    k = 9 : {2,3,4} {1,5,7} {3,5,6} {0,2,7} {0,1,3} {4,6,7} {1,2,6} {0,4,5}
    k = 10: {1,3,5} {2,4,7} {2,3,6} {0,5,7} {0,3,4} {1,6,7} {0,1,2} {4,5,6}

Any family satisfying the rule certifies; this one is exhibited and certified.

### Verification methodology

Two independent gates, sharing nothing:

1. **Producer gate (C#, exact ℚ(√2) arithmetic over big-integer rationals):** for every one of the 604·603/2 = 182,106 pairs, two separately-implemented exact checks — 2⟨p,q⟩ ≤ r² and |p−q|² ≥ r² with r² = 4 — are computed and required to agree (a disagreement would flag a verifier bug rather than return a verdict). All points are confirmed to share squared norm exactly 4.
2. **Independent checker (`verify_einstein604.py`, ~40 lines, pure Python big integers, no floats, no shared code):** consumes the ×3-scaled encoding (each coordinate an integer pair (x, y) meaning x + y√2) and checks ‖v‖² = 36 for all points and ⟨v,w⟩ ≤ 18 for all pairs.

Both gates pass, and both independently report the same exact contact statistics:

- maximum pairwise inner product: **exactly 2** (the kissing bound is attained, not merely approached);
- **19,704 tight pairs** (⟨p,q⟩ = 2 exactly), i.e. ≈ 10.8% of all pairs; mean tight-degree ≈ 65 per point.

The tight graph is where decimal verification is structurally blind (2 versus 2 ± 10⁻⁸⁰ is invisible at any finite precision on the wrong side); it is exactly what downstream rigidity/augmentation analysis needs.

### Certificate format

`einstein604-d11-N604.json` is self-contained:

- `points` — 604 × 11 exact coordinate strings over ℚ(√2), e.g. `"2/3√2"`, `"-1"`;
- `scaledPointsZSqrt2` — the same points ×3, each coordinate as `[x, y]` = x + y√2 with x, y ∈ ℤ (the checker's input; scaled condition ‖v‖² = 36, ⟨v,w⟩ ≤ 18);
- provenance and evidence fields (`maxTwiceInnerProduct`, `tightPairCount`, part sizes 496/96/12, timestamp).

To re-verify from scratch, with no trust in the producer:

    python verify_einstein604.py einstein604-d11-N604.json

Expected output: `OK: 604 points certified independently, K(11) >= 604; 19704 tight pairs`. A further re-check in SageMath/PARI over the number field ℚ(√2) is straightforward from the `scaledPointsZSqrt2` array and is invited.

### Scope of the claim

- This certifies the **known lower bound** K(11) ≥ 604 exactly. It does not improve the bound (the best upper bound is 868, de Laat–Leijenhorst 2024), and it makes **no maximality claim** about the configuration — whether a 605th point can be added, with or without perturbing the 604, is open and under active investigation.
- Priority for the configuration itself belongs entirely to Bianchi, Kwon, Pappu and Zou (arXiv:2606.10402). This artifact contributes exactness: the certificate, the reconstructed layer datum, and the exact contact structure.
- "First fully symbolic certificate" is asserted as of 6 July 2026 to the best of our knowledge: the discovering platform's exact-arithmetic branch handles only finite-decimal coordinates (its √2-involving checks are high-precision decimal), and we know of no other published exact treatment. We would welcome correction.

### Contact

Karl Baker — karl.baker@audacia.co.uk
