---
uid: MK-N1HZ5Q
kind: collection
subtype: chapter_handout
slug: ch04-induction-and-recursion-handout
status: canonical
schema_version: 2.0.0
lang: en
title_fa: جزوه جمع‌بندی فصل ۴ استقرای ریاضی و بازگشت
title_en: Chapter 4 Handout Induction and Recursion
aliases: []
slogan_fa: مرور یکپارچه استقرای ریاضی، بازگشت، استقرای قوی و اصل خوش‌ترتیبی
slogan_en: Unified review of mathematical induction, recursion, strong induction, and well-ordering
msc_primary: '03B10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - velleman-3e#Sec6.1-6.4:p273-316
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:50:22Z'
updated: '2026-12-03T20:50:22Z'
rel_requires:
  - ch03-proof-strategies-handout
tags:
  - chapter-handout
  - induction
  - recursion
  - velleman-ch6
  - stage1-english
---

:::abstract[Chapter Roadmap and Learning Objectives]
Chapter 4 of our curriculum covers Velleman (*How to Prove It*, 3rd ed., §§6.1–6.4, pp. 273–316), completing **Block 1 (Velleman)**. Building directly on [[ch03-proof-strategies-handout]], we develop ordinary mathematical induction, geometric recursive decomposition (tromino tiling), recursive definitions and sigma notation, strong induction, and the Well-Ordering Principle. Standing conventions ($\mathbb{N} = \{1, 2, 3, \dots\}$ vs. $\mathbb{N}_0 = \{0, 1, 2, \dots\}$) are set in [[theory-foundations-to-topology]].
:::

```mermaid
flowchart LR
    S1["6.1 Ordinary Induction"] --> S2["6.2 Tromino Tiling"]
    S2 --> S3["6.3 Recursion & Summations"]
    S3 --> S4["6.4 Strong Induction & Well-Ordering"]
```

---

## 1. Proof by Mathematical Induction (Velleman §6.1, pp. 273–280)

Mathematical induction proves universal statements $\forall n \in \mathbb{N}_0\, P(n)$ by launching a chain of modus ponens from a base case $P(0)$ (or shifted base $P(n_0)$) through the inductive step $\forall n\,(P(n) \to P(n+1))$:

* [[principle-of-mathematical-induction]] — Formal statement of ordinary induction, modus ponens justification, base case vs. inductive hypothesis, shifted base cases, and divisibility (Example 6.1.2: $3 \mid (n^3 - n)$).
* [[theorem-induction-example-6-1-1]] — Velleman Example 6.1.1 (pp. 274–275): sum of powers of two, $2^0 + 2^1 + \cdots + 2^n = 2^{n+1} - 1$.
* [[proof-induction-example-6-1-1]] — Step-by-step rigorous inductive proof of [[theorem-induction-example-6-1-1]].
* [[induction-inequalities-and-shifted-base]] — Worked textbook examples of inequalities with shifted base (Example 6.1.3: $2^n > n^2$ for $n \ge 5$) and polygon interior angles (Example 6.2.3).

---

## 2. More Examples — Tromino Tiling (Velleman §6.2, pp. 280–292)

Induction reaches far beyond algebraic identities: subdividing a $2^{n+1} \times 2^{n+1}$ grid into four $2^n \times 2^n$ quadrants yields both a constructive proof and a recursive tiling algorithm:

* [[theorem-tromino-tiling]] — Velleman Example 6.2.4 (pp. 285–287): every $2^n \times 2^n$ square grid with one square removed can be covered by L-shaped trominoes.
* [[proof-tromino-tiling]] — Constructive inductive proof of [[theorem-tromino-tiling]] via central tile placement and quadrant subdivision.
* [[tromino-tiling-visual-lab]] — Interactive GeoGebra visualization of recursive quadrant subdivision and L-tromino placement.

:::quick-check[True or False: In the constructive proof of the Tromino Tiling Theorem, placing a single L-tromino at the center of a $2^{n+1} \times 2^{n+1}$ grid reduces the remaining area to four $2^n \times 2^n$ subgrids each missing exactly one square.]{answer="true"}
True. One quadrant already misses the original removed square, and the central L-tromino is oriented to cover one corner square in each of the other three quadrants, enabling the inductive hypothesis on all four quadrants.
:::

---

## 3. Recursion and Summations (Velleman §6.3, pp. 293–303)

Just as induction proves properties step by step, recursion defines sequences and operations step by step—replacing informal ellipses (`...`) with exact base and recurrence equations:

* [[recursive-definitions-and-summations]] — Recursive definitions of $n!$, $a^n$, and $\sum_{i=m}^{n} a_i$; inductive proofs of recursive properties (Examples 6.3.1–6.3.3); and strengthening the inductive hypothesis in Theorem 6.3.4 ($(1+x)^n \ge 1 + nx$).

---

## 4. Strong Induction, Well-Ordering, and Induction Pitfalls (Velleman §6.4, pp. 303–316)

When proving $P(n)$ requires earlier values beyond $n - 1$, strong induction assumes $\forall k < n\, P(k)$ and implies the Well-Ordering Principle:

* [[strategy-strong-induction]] — Formal strong induction strategy, vacuous-truth justification at $n = 0$, and the initial-cases subtlety when stepping back to $n - 2$ or $n - m$.
* [[well-ordering-principle]] — Velleman Theorem 6.4.4 (p. 309): every nonempty subset of $\mathbb{N}_0$ (and hence of $\mathbb{N}$) has a smallest element, proved from strong induction via contrapositive.
* [[strong-induction-worked-examples]] — Worked textbook proofs of the Division Algorithm (Theorem 6.4.1), Prime Factorization (Theorem 6.4.2), Fibonacci closed form (Theorem 6.4.3), and irrationality of $\sqrt{2}$ via Well-Ordering (Theorem 6.4.5).
* [[pitfall-induction-base-and-step-errors]] — Diagnosing omitted base cases, circularly assuming $\forall n\, P(n)$, and broken small-$n$ inductive bridges.

:::remark[Scope Note on Velleman Section 6.5]{foldable}
Velleman §6.5 (*Closures Again*, pp. 316–322) is intentionally omitted from Chapter 4 because it depends on closures of sets under relations and functions from Velleman Chapters 4–5, which are developed systematically in Block 2 (Halmos).
:::

---

## 5. Selected Chapter 4 Exercises Overview (Velleman §§6.1–6.4)

* **§6.1 (pp. 278–280):** Summation formulas, divisibility by $2, 6, 9, 24, 64$, polynomial-vs-exponential inequalities ($2^n > n^3$ for $n \ge 10$), and parity of integers.
* **§6.2 (pp. 289–292):** Partial/total orders on finite sets, Fermat numbers, generalized triangle and AM–GM inequalities, power-set cardinality ($|\mathcal{P}(A)| = 2^n$), and geometric tilings.
* **§6.3 (pp. 299–303):** Telescoping sums, harmonic numbers, linearity of $\sum$, exponent laws, binomial coefficients and Pascal's triangle, and closed forms for recursive sequences.
* **§6.4 (pp. 311–316):** Justifying strong induction from ordinary induction, irrationality proofs via well-ordering, postage/bead combinations, Fibonacci and Lucas identities, and uniqueness in the division algorithm.
