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
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Chap1:p1-23
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-06T01:30:00Z'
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
This handout covers **100% of Rudin Chapter 1 (`1.1–1.38`, Dedekind Cuts, and Exercises `1–20`)**, building the analytic core for Metric Topology (Rudin Chapter 2). Paired with two gateway primers, two interactive GeoGebra visual labs, a one-page exam cheatsheet, and a simulated midterm, it turns Foundations logic ([[ch06-order-choice-and-countability-handout]] and [[theory-foundations-to-topology]]) into working real analysis.
:::

**In plain terms:** Calculus gives you formulas; Rudin Chapter 1 builds the gap-free number line $\mathbb{R}$, the complex plane $\mathbb{C}$, and Euclidean space $\mathbb{R}^k$ so limits and distances never break.:sidenote[Start with the two gateway primers below before diving into Rudin 1.1 if proofs with nested quantifiers or inequalities feel terse.]

```mermaid
flowchart LR
    S0["Gateways: Paradoxes & Proof Reading"] --> S1["1.1 Gaps in Q"]
    S1 --> S2["1.5-1.18 Order & Fields"]
    S2 --> S3["1.19-1.23 R, Roots & Visual Lab"]
    S3 --> S4["1.24-1.35 C, Schwarz & Loci Lab"]
    S4 --> S5["1.36-1.38 Euclidean R^k"]
    S3 --> S6["Appendix: Dedekind Cuts"]
    S5 --> S7["Exercises 1-20 & Exam Kit"]
    S6 --> S7
```

---

## 0. Gateway Primers: Why Analysis & How to Read Rudin

Before proving theorems from Rudin Chapter 1, two short gateway guides build the intuition and reading habits you will use in every proof ahead:

* [[why-do-analysis-paradoxes]] — Motivation from Tao (§1.1–1.2), Cummings (§1.1–1.2), and Mattuck (Preface): how hidden division by zero, divergent series, and Zeno's paradoxes force us from loose equalities to controlled inequalities.
* [[how-to-read-rudin-proofs]] — Proof-reading toolkit from Alcock (§2.9–2.10, §3.5) and Hodds–Alcock–Inglis (2014): quantifier game semantics (Adversary vs. Prover), converse checks, and self-explanation drills.

---

## 1. Irrationality of Square Root of 2 and Order Gaps in Q (Rudin 1.1)

Rudin opens analysis by showing that $\mathbb{Q}$ is algebraically and order-theoretically incomplete:

* [[theorem-irrationality-of-sqrt2]] — Rudin 1.1: no rational $p \in \mathbb{Q}$ satisfies $p^2 = 2$, and the rational sets $A = \{p > 0 \mid p^2 < 2\}$ and $B = \{p > 0 \mid p^2 > 2\}$ lack a largest and a smallest element respectively.
* [[proof-irrationality-of-sqrt2]] — Rudin 1.1: parity contradiction on lowest-terms $p = m/n$ paired with Rudin's rational nudge $q = p - (p^2 - 2)/(p + 2)$.

---

## 2. Ordered Sets and the Least-Upper-Bound Property (Rudin 1.5–1.11)

To pinpoint what $\mathbb{Q}$ lacks in pure order language, Rudin formalizes strict orders, bounds, suprema, and completeness:

* [[ordered-set-and-least-upper-bound-property]] — Rudin 1.5–1.10: strict orders, upper and lower bounds, supremum ($\sup E$), infimum ($\inf E$), and the least-upper-bound property.
* [[theorem-lub-implies-glb]] — Rudin 1.11: every ordered set with the least-upper-bound property automatically satisfies the greatest-lower-bound property.
* [[pitfall-supremum-vs-maximum]] — Rudin 1.7–1.11: separating $\sup E$ from $\max E$, checking nonemptiness and boundedness hypotheses, and testing arbitrary bounds.

---

## 3. Fields and Ordered Fields (Rudin 1.12–1.18)

Combining arithmetic axioms with order compatibility creates the algebraic framework for inequalities:

* [[field-axioms-and-arithmetic-props]] — Rudin 1.12–1.16: addition, multiplication, and distributive axioms, cancellation laws, uniqueness of $0$ and $1$, and sign rules.
* [[ordered-field-and-order-props]] — Rudin 1.17–1.18: order preservation under addition and positive multiplication, $x^2 > 0$ for $x \neq 0$ (hence $1 > 0$), and reciprocal reversal.

:::quick-check[True or False: Every ordered field automatically satisfies the least-upper-bound property.]{answer="false"}
False. The rational numbers $\mathbb{Q}$ form an ordered field, yet the bounded nonempty subset $A = \{p \in \mathbb{Q} : p > 0,\, p^2 < 2\}$ has no least upper bound in $\mathbb{Q}$ ([[theorem-irrationality-of-sqrt2]]).
:::

---

## 4. The Real Field, Archimedean Property, and nth Roots (Rudin 1.19–1.21)

Completeness turns an ordered field into $\mathbb{R}$, unlocking density of $\mathbb{Q}$ and existence of positive roots:

* [[real-field-existence-theorem]] — Rudin 1.19: existence of an ordered field $\mathbb{R}$ with the least-upper-bound property containing $\mathbb{Q}$ as an ordered subfield.
* [[archimedean-property-and-density-of-q]] — Rudin 1.20: (a) Archimedean property ($nx > y$ for some $n \in \mathbb{N}$ when $x > 0$) and (b) density of $\mathbb{Q}$ in $\mathbb{R}$ ($x < p < y$).
* [[theorem-existence-of-nth-roots]] — Rudin 1.21: existence and uniqueness of a positive real $y = x^{1/n}$ with $y^n = x$ for $x > 0$ and $n \in \mathbb{N}$, plus $(ab)^{1/n} = a^{1/n}b^{1/n}$.
* [[proof-existence-of-nth-roots]] — Rudin 1.21: interactive supremum proof ruling out $y^n < x$ and $y^n > x$ via $b^n - a^n < (b - a) n b^{n-1}$.
* [[supremum-and-nth-root-visual-lab]] — Interactive GeoGebra lab visualizing the $\varepsilon$-characterization of $\sup E$ and Rudin's binomial nudge $y + h$ for $\sqrt{2}$.:sidenote[Use the `mode` slider in this lab to jump between $\sup E$ on $\{2 - 1/m\}$ and the $y + h$ perturbation on $t \mapsto t^2$.]

---

## 5. Decimals, Extended Reals, Complex Field, and Dedekind Cuts (Rudin 1.22–1.35 & Appendix)

Rudin completes one-dimensional analysis by linking completeness to decimals, extending $\mathbb{R}$ by $\pm\infty$, constructing $\mathbb{C}$ with its modulus and Schwarz inequality, and exhibiting Dedekind cuts:

* [[decimals-and-extended-real-system]] — Rudin `1.22–1.23`: decimal expansions $n_0.n_1n_2\dots = \sup E$ and the extended real system $[-\infty, +\infty]$.
* [[complex-field-and-modulus]] — Rudin `1.24–1.34`: complex field axioms, subfield embedding of $\mathbb{R}$, $i^2 = -1$, conjugate and modulus rules, and complex triangle inequality.
* [[complex-loci-visual-lab]] — Interactive GeoGebra lab exploring circles, perpendicular bisectors, ellipses, and Apollonius circles $|z - A| = k|z - B|$ through the $k = 1$ transition.
* [[theorem-complex-schwarz-inequality]] — Rudin `1.35`: complex Schwarz inequality $|\sum a_j \overline{b_j}|^2 \le \sum |a_j|^2 \sum |b_j|^2$ and linear-dependence equality criterion.
* [[proof-complex-schwarz-inequality]] — Rudin `1.35`: interactive algebraic proof separating $B = 0$ and expanding $\sum |B a_j - C b_j|^2 \ge 0$.
* [[dedekind-cuts-construction-of-r]] — Rudin Appendix (Steps `1–9`, pp. 17–21): constructing $\mathbb{R}$ from Dedekind cuts of $\mathbb{Q}$ and verifying the ordered-field and completeness axioms.

---

## 6. Euclidean Space, Inner Product, and Norm Inequalities (Rudin 1.36–1.38)

Extending $\mathbb{R}$ to $k$ coordinates yields the primary geometric metric space of real analysis:

* [[euclidean-space-inner-product-and-norm]] — Rudin `1.36` and `1.38`: vector space $\mathbb{R}^k$, inner product $\mathbf{x} \cdot \mathbf{y} = \sum_{i=1}^k x_i y_i$, and Euclidean norm $|\mathbf{x}| = (\mathbf{x} \cdot \mathbf{x})^{1/2}$.
* [[theorem-cauchy-schwarz-and-triangle-inequality]] — Rudin `1.37` (a)–(f): norm positivity, definiteness, scaling, Cauchy–Schwarz inequality $|\mathbf{x}\cdot\mathbf{y}| \le |\mathbf{x}||\mathbf{y}|$, triangle inequality, and metric triangle inequality (plus Bergman's addendum (g)).
* [[proof-cauchy-schwarz-and-triangle-inequality]] — Rudin `1.37`: quadratic nonnegativity proof of Cauchy–Schwarz (with Silvia Excursion 3.1.6) and Rudin's deduction of the triangle inequalities.

---

## 7. Solved Exercises Hub & Exam Preparation Kit (Rudin Chapter 1)

Test your mastery across all 20 textbook exercises, a one-page synthesis, and a timed midterm simulation:

* [[ch07-rudin-ch1-exercises-hub]] — Centralized index covering **Order & Suprema (Ex. 1–5)**, **Real Exponents & Logs (Ex. 6–7)**, **Complex Field & Schwarz Equality (Ex. 8–15)**, **Euclidean Geometry $\mathbb{R}^k$ (Ex. 16–19)**, and **Dedekind Cuts Without Axiom (III) (Ex. 20)**.
* [[ch07-exam-cheatsheet-and-counterexamples]] — One-page implication map of Rudin Chapter 1, ordered-field vs. completeness split, 10 golden counterexamples, and symbolic definition drills.
* [[ch07-mock-midterm-exam]] — Realistic 75-minute midterm simulation with 6 confidence-based interactive MCQs, 6 True/False counterexample items, and 2 guided proofs.:sidenote[Try the mock exam closed-book before opening the cheatsheet or exercise solutions to calibrate your proof speed.]

:::tip[30-Second Takeaway]
Rudin Chapter 1 moves from $\mathbb{Q}$'s gaps ($\sqrt{2} \notin \mathbb{Q}$) to complete $\mathbb{R}$ via the least-upper-bound property, builds $\mathbb{C}$ and $\mathbb{R}^k$, and locks down the Schwarz and triangle inequalities. Pair the core notes with [[why-do-analysis-paradoxes]], [[how-to-read-rudin-proofs]], both visual labs, and the exam kit before starting Chapter 2.
:::
