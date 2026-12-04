---
uid: MK-NJCEHS
kind: collection
subtype: chapter_handout
slug: ch07-real-and-euclidean-spaces-handout
status: canonical
schema_version: 2.0.0
lang: en
title_fa: درسنامهٔ فصل ۱ رودین — دستگاه اعداد حقیقی، مختلط و فضای اقلیدسی
title_en: 'Rudin Chapter 1 Handout: Real, Complex, and Euclidean Spaces'
aliases: []
slogan_fa: مرور یکپارچهٔ ترتیب، میدان مرتب، کامل بودن R، خاصیت ارشمیدسی، ریشهٔ nام و فضای اقلیدسی R^k
slogan_en: Unified summary of order, ordered fields, completeness of R, Archimedean property, nth roots, and R^k
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Chap1:p1-23
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - theorem-irrationality-of-sqrt2
  - real-field-existence-theorem
  - archimedean-property-and-density-of-q
  - theorem-complex-schwarz-inequality
  - theorem-cauchy-schwarz-and-triangle-inequality
tags:
  - chapter-handout
  - real-numbers
  - ordered-fields
  - completeness
  - archimedean-property
  - complex-numbers
  - dedekind-cuts
  - euclidean-space
  - cauchy-schwarz
  - rudin
  - stage1-english
---

:::abstract[Chapter Roadmap and Learning Objectives]
This handout covers **100% of Rudin Chapter 1 (`1.1–1.38`, the Dedekind-Cuts Appendix, and Exercises `1–20`)**, constructing the analytic foundation needed for Metric Topology (Rudin Chapter 2). Building on the Foundations curriculum ([[ch06-order-choice-and-countability-handout]] and [[theory-foundations-to-topology]]), we diagnose the order gaps in $\mathbb{Q}$, formalize ordered sets and ordered fields, introduce $\mathbb{R}$, extended reals, $\mathbb{C}$, complex Schwarz, Euclidean $\mathbb{R}^k$, and Dedekind cuts, and provide interactive Socratic solutions for all 20 Chapter 1 exercises.
:::

```mermaid
flowchart LR
    S1["1.1 Gaps in Q"] --> S2["1.5-1.11 Ordered Sets & LUB"]
    S2 --> S3["1.12-1.18 Ordered Fields"]
    S3 --> S4["1.19-1.23 R, nth Roots & Decimals"]
    S4 --> S5["1.24-1.35 Complex Field & Schwarz"]
    S5 --> S6["1.36-1.38 Euclidean R^k"]
    S4 --> S7["Appendix: Dedekind Cuts"]
    S6 --> S8["Exercises 1.1-1.20 Hub"]
    S7 --> S8
```

---

## 1. Irrationality of Square Root of 2 and Order Gaps in Q (Rudin 1.1)

Rudin opens analysis by showing that $\mathbb{Q}$ is algebraically and order-theoretically incomplete:

* [[theorem-irrationality-of-sqrt2]] — Rudin 1.1: no rational $p \in \mathbb{Q}$ satisfies $p^2 = 2$, and the rational sets $A = \{p > 0 \mid p^2 < 2\}$ and $B = \{p > 0 \mid p^2 > 2\}$ have no largest and no smallest element respectively.
* [[proof-irrationality-of-sqrt2]] — Rudin 1.1: parity contradiction on lowest-terms $p = m/n$ together with Rudin's rational map $q = p - (p^2 - 2)/(p + 2)$.

---

## 2. Ordered Sets and the Least-Upper-Bound Property (Rudin 1.5–1.11)

To express what $\mathbb{Q}$ lacks in purely order-theoretic language, Rudin introduces strict orders, bounds, suprema, and the completeness property:

* [[ordered-set-and-least-upper-bound-property]] — Rudin 1.5–1.10: strict order relations, upper and lower bounds, supremum ($\sup E$), infimum ($\inf E$), and the least-upper-bound property.
* [[theorem-lub-implies-glb]] — Rudin 1.11: every ordered set with the least-upper-bound property automatically possesses the greatest-lower-bound property.
* [[pitfall-supremum-vs-maximum]] — Rudin 1.7–1.11: distinguishing supremum from maximum, verifying nonemptiness and boundedness hypotheses, and avoiding arbitrary upper-bound confusion.

---

## 3. Fields and Ordered Fields (Rudin 1.12–1.18)

Combining arithmetic structure with order axioms yields the exact algebraic environment for inequalities:

* [[field-axioms-and-arithmetic-props]] — Rudin 1.12–1.16: addition, multiplication, and distributive axioms of a field together with cancellation laws, uniqueness of identities/inverses, and sign rules.
* [[ordered-field-and-order-props]] — Rudin 1.17–1.18: compatibility of order with addition and positive multiplication, squares of nonzero elements are positive ($1 > 0$), and reciprocal reversal.

:::quick-check[True or False: Every ordered field automatically satisfies the least-upper-bound property.]{answer="false"}
False. The rational numbers $\mathbb{Q}$ form an ordered field, yet the bounded nonempty subset $A = \{p \in \mathbb{Q} : p > 0,\, p^2 < 2\}$ has no least upper bound in $\mathbb{Q}$ ([[theorem-irrationality-of-sqrt2]]).
:::

---

## 4. The Real Field, Archimedean Property, and nth Roots (Rudin 1.19–1.21)

Completeness transforms an ordered field into the real number system $\mathbb{R}$, immediately unlocking density of $\mathbb{Q}$ and existence of roots:

* [[real-field-existence-theorem]] — Rudin 1.19: existence of an ordered field $\mathbb{R}$ with the least-upper-bound property containing $\mathbb{Q}$ as a subfield (with optional reference to the Dedekind-cut construction in Rudin's Appendix).
* [[archimedean-property-and-density-of-q]] — Rudin 1.20: (a) Archimedean property ($nx > y$ for some $n \in \mathbb{N}$ when $x > 0$) and (b) density of $\mathbb{Q}$ in $\mathbb{R}$ ($x < p < y$), with verbatim Rudin proof.
* [[theorem-existence-of-nth-roots]] — Rudin 1.21: existence and uniqueness of a positive real $y = x^{1/n}$ with $y^n = x$ for every $x > 0$ and $n \in \mathbb{N}$, plus the multiplicativity corollary $(ab)^{1/n} = a^{1/n}b^{1/n}$.
* [[proof-existence-of-nth-roots]] — Rudin 1.21: interactive supremum proof ruling out $y^n < x$ and $y^n > x$ via the binomial difference bound $b^n - a^n < (b - a) n b^{n-1}$.

---

## 5. Decimals, Extended Reals, Complex Field, and Dedekind Cuts (Rudin 1.22–1.35 & Appendix)

Rounding out the one-dimensional foundations, Rudin links completeness to infinite decimals, extends $\mathbb{R}$ by $\pm\infty$, constructs the complex field $\mathbb{C}$ with its modulus and complex Schwarz inequality, and exhibits Dedekind cuts explicitly:

* [[decimals-and-extended-real-system]] — Rudin `1.22–1.23`: decimal expansions $n_0.n_1n_2\dots = \sup E$ and the extended real number system $[-\infty, +\infty]$.
* [[complex-field-and-modulus]] — Rudin `1.24–1.34`: complex field axioms, subfield embedding of $\mathbb{R}$, $i^2 = -1$, conjugate and modulus properties, and the complex triangle inequality.
* [[theorem-complex-schwarz-inequality]] — Rudin `1.35`: complex Cauchy–Schwarz inequality $|\sum a_j \overline{b_j}|^2 \le \sum |a_j|^2 \sum |b_j|^2$ and equality criterion.
* [[proof-complex-schwarz-inequality]] — Rudin `1.35`: interactive algebraic proof evaluating $\sum |B a_j - C b_j|^2 \ge 0$.
* [[dedekind-cuts-construction-of-r]] — Rudin Chapter 1 Appendix (Steps `1–9`, pp. 17–21): constructing $\mathbb{R}$ from Dedekind cuts of $\mathbb{Q}$ and verifying the ordered-field and least-upper-bound axioms.

---

## 6. Euclidean Space, Inner Product, and Norm Inequalities (Rudin 1.36–1.38)

Extending $\mathbb{R}$ to $k$ coordinates yields the primary geometric metric space of real analysis:

* [[euclidean-space-inner-product-and-norm]] — Rudin `1.36` and `1.38`: vector space $\mathbb{R}^k$, inner product $\mathbf{x} \cdot \mathbf{y} = \sum_{i=1}^k x_i y_i$, and Euclidean norm $|\mathbf{x}| = (\mathbf{x} \cdot \mathbf{x})^{1/2}$.
* [[theorem-cauchy-schwarz-and-triangle-inequality]] — Rudin `1.37` (a)–(f): norm positivity, definiteness, scaling, Cauchy–Schwarz inequality $|\mathbf{x}\cdot\mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$, triangle inequality, and metric triangle inequality (plus Bergman's addendum (g)).
* [[proof-cauchy-schwarz-and-triangle-inequality]] — Rudin `1.37`: self-contained real quadratic proof of Cauchy–Schwarz and verbatim Rudin deduction of the triangle inequalities.

---

## 7. Complete Solved Exercises Hub (Rudin Chapter 1, Exercises 1–20)

All 20 exercises of Baby Rudin Chapter 1 are solved in full rigor with 3-tier Socratic hint ladders, structured proofs, and edge-case diagnostics inside:

* [[ch07-rudin-ch1-exercises-hub]] — Centralized index covering **Rational/Irrational & Ordered-Set Supremum Proofs (Ex. 1–5)**, **Real Exponentiation & Logarithms (Ex. 6–7)**, **Complex Field, Lexicographic Order & Schwarz Equality (Ex. 8–15)**, **Euclidean Geometry & Parallelogram Law in $\mathbb{R}^k$ (Ex. 16–19)**, and **Modified Dedekind Cuts Without Axiom (III) (Ex. 20)**.
