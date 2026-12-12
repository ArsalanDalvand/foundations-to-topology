---
uid: MK-QW3JGX
kind: collection
subtype: problem_set
slug: ch07-rudin-ch1-exercises-hub
status: canonical
schema_version: 2.0.0
lang: en
title_fa: مجموعهٔ تمرین‌های فصل ۱ رودین — اعداد حقیقی، مختلط و فضای اقلیدسی
title_en: 'Rudin Chapter 1 Problem Set Hub: Real, Complex, and Euclidean Systems'
aliases: []
slogan_fa: راهنمای جامع ۲۰ تمرین فصل ۱ رودین در چهار خوشهٔ موضوعی، نقشهٔ وابستگی و جدول سطح دشواری
slogan_en: Unified problem-set hub for all 20 Rudin Chapter 1 exercises across 4 thematic clusters with difficulty tiers
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex1.1-1.20:p21-23
  - silvia-companion-1999#Sec1.5:p43-48
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:10:00Z'
updated: '2026-12-04T15:10:00Z'
rel_requires:
  - ch07-real-and-euclidean-spaces-handout
  - real-field-existence-theorem
  - complex-field-and-modulus
  - euclidean-space-inner-product-and-norm
  - dedekind-cuts-construction-of-r
tags:
  - problem-set
  - rudin-ch1
  - real-numbers
  - complex-numbers
  - euclidean-space
  - dedekind-cuts
  - stage1-english
---

:::abstract[Problem-Set Overview & Study Roadmap]
This hub organizes all **20 exercises of Rudin Chapter 1** (*The Real and Complex Number Systems*, pp. 21–23) into four problem clusters.:sidenote[Start with [[ch07-exam-cheatsheet-and-counterexamples]] for quick definitions or test yourself first on [[ch07-mock-midterm-exam]].] Building directly on [[ch07-real-and-euclidean-spaces-handout]], [[complex-field-and-modulus]], [[theorem-complex-schwarz-inequality]], and [[dedekind-cuts-construction-of-r]], these exercises stress-test completeness, real powers, complex arithmetic, $\mathbb{R}^k$ geometry, and Dedekind's axiom (III).
:::

```mermaid
flowchart LR
    T0["Ch 1 Theory Core (1.1-1.37 & Appendix)"] --> A["Cluster 1: Order & Exponents (Ex. 1-7)"]
    T0 --> B["Cluster 2: Complex Field & Schwarz (Ex. 8-15)"]
    T0 --> C["Cluster 3: Euclidean Geometry R^k (Ex. 16-19)"]
    T0 --> D["Cluster 4: Dedekind Cuts (Ex. 20)"]
    A --> CH2["Bridge to Ch 2 Metric Topology"]
    B --> CH2
    C --> CH2
```

---

## 1. Thematic Problem Clusters

### Cluster 1: Ordered Sets, Suprema, and Real Exponentiation (Ex. 1–7)

This cluster develops fluency with rational/irrational arithmetic, field axioms, supremum–infimum duality, and the construction of real powers $b^x$ and logarithms $\log_b y$ purely from the least-upper-bound property of $\mathbb{R}$ ([[real-field-existence-theorem]]).

* **Foundational:** [[rudin-ch1-ex-01]] (rational/irrational closure), [[rudin-ch1-ex-02]] (irrationality of $\sqrt{12}$), [[rudin-ch1-ex-03]] (Proposition 1.15 multiplicative laws), [[rudin-ch1-ex-04]] ($\alpha \le \beta$ for lower and upper bounds).
* **Intermediate:** [[rudin-ch1-ex-05]] (reflection identity $\inf A = -\sup(-A)$).
* **Advanced:** [[rudin-ch1-ex-06]] (defining $b^x$ for $b > 1$ and proving $b^{x+y} = b^x b^y$), [[rudin-ch1-ex-07]] (existence and uniqueness of $\log_b y$).

### Cluster 2: The Complex Field, Square Roots, and Inequalities (Ex. 8–15)

Here we contrast $\mathbb{C}$ with ordered fields, explore lexicographic order vs. completeness, verify polar/root representations, and master triangle and Cauchy–Schwarz inequalities.

* **Foundational:** [[rudin-ch1-ex-08]] (no ordered-field structure on $\mathbb{C}$), [[rudin-ch1-ex-11]] (polar form $z = rw$ with $|w| = 1$), [[rudin-ch1-ex-12]] (iterated triangle inequality), [[rudin-ch1-ex-13]] (reverse triangle inequality), [[rudin-ch1-ex-14]] (unit-circle identity $|1+z|^2 + |1-z|^2 = 4$).
* **Intermediate:** [[rudin-ch1-ex-09]] (lexicographic order on $\mathbb{C}$ lacks LUB), [[rudin-ch1-ex-10]] (explicit formula for complex square roots), [[rudin-ch1-ex-15]] (equality criterion in Cauchy–Schwarz).

### Cluster 3: Euclidean Geometry in $\mathbb{R}^k$ (Ex. 16–19)

These exercises turn the inner product and Euclidean norm ([[euclidean-space-inner-product-and-norm]]) into concrete geometric tools: orthogonal complements, parallelograms, and spheres in arbitrary dimension $k$.

* **Foundational:** [[rudin-ch1-ex-17]] (parallelogram law and geometric meaning), [[rudin-ch1-ex-18]] (existence of nonzero orthogonal vectors for $k \ge 2$ vs. failure at $k = 1$).
* **Intermediate:** [[rudin-ch1-ex-19]] (Apollonius sphere $|\mathbf{x}-\mathbf{a}| = 2|\mathbf{x}-\mathbf{b}|$).
* **Advanced:** [[rudin-ch1-ex-16]] (equidistant points $|\mathbf{z}-\mathbf{x}| = |\mathbf{z}-\mathbf{y}| = r$ across dimensions $k \ge 3, 2, 1$).

### Cluster 4: Foundations via Dedekind Cuts (Ex. 20)

This capstone exercise tests why Dedekind's no-largest-element axiom (III) is indispensable when constructing $\mathbb{R}$ from $\mathbb{Q}$.

* **Advanced:** [[rudin-ch1-ex-20]] (omitting property (III) preserves LUB and (A1)–(A4) with zero $0^\# = \{r \le 0\}$, while breaking additive inverses (A5)).

> **Before Solving Exercises 16–19:** Explore the Apollonius transition visually in [[complex-loci-visual-lab]] and review the core theorem network in [[ch07-exam-cheatsheet-and-counterexamples]]. When finished, benchmark your readiness on [[ch07-mock-midterm-exam]].:sidenote[In Cluster 1 (Ex. 6–7), Rudin avoids calculus completely and constructs $b^x$ and logarithms solely from rational approximations and the least-upper-bound axiom.]

---

## 2. Complete Exercise Index (Exercises 1.1–1.20)

| # | Exercise Note | Core Topic | Primary Tools / Theorems | Difficulty Tier |
| :--- | :--- | :--- | :--- | :--- |
| 1 | [[rudin-ch1-ex-01]] | Rational + irrational sums and products | Field axioms, proof by contradiction | Foundational |
| 2 | [[rudin-ch1-ex-02]] | No rational $p$ with $p^2 = 12$ | Divisibility by $3$, parity argument | Foundational |
| 3 | [[rudin-ch1-ex-03]] | Proof of Proposition 1.15 | Field axioms (M1)–(M5) | Foundational |
| 4 | [[rudin-ch1-ex-04]] | Lower bound $\le$ upper bound | Nonempty ordered sets, transitivity | Foundational |
| 5 | [[rudin-ch1-ex-05]] | $\inf A = -\sup(-A)$ | Order reversal, LUB property | Intermediate |
| 6 | [[rudin-ch1-ex-06]] | Real exponentiation $b^x$ ($b > 1$) | $n$-th roots, $\sup$, density of $\mathbb{Q}$ | Advanced |
| 7 | [[rudin-ch1-ex-07]] | Existence and uniqueness of $\log_b y$ | Archimedean property, $b^x$ laws | Advanced |
| 8 | [[rudin-ch1-ex-08]] | $\mathbb{C}$ cannot be an ordered field | Ordered-field squares $z^2 \ge 0$ | Foundational |
| 9 | [[rudin-ch1-ex-09]] | Lexicographic order on $\mathbb{C}$ and LUB | Strict order axioms, counterexample | Intermediate |
| 10 | [[rudin-ch1-ex-10]] | Explicit complex square roots | Conjugates, modulus, real roots | Intermediate |
| 11 | [[rudin-ch1-ex-11]] | Polar decomposition $z = rw$ | Modulus $\lvert w \rvert = 1$, $z = 0$ non-uniqueness | Foundational |
| 12 | [[rudin-ch1-ex-12]] | Iterated triangle inequality | Induction, Theorem 1.33(e) | Foundational |
| 13 | [[rudin-ch1-ex-13]] | Reverse triangle inequality | Theorem 1.33(e) via $x = (x-y)+y$ | Foundational |
| 14 | [[rudin-ch1-ex-14]] | Evaluation of $\lvert 1+z \rvert^2 + \lvert 1-z \rvert^2$ | Conjugate identity $z\overline{z} = 1$ | Foundational |
| 15 | [[rudin-ch1-ex-15]] | Equality in Cauchy–Schwarz | Theorem 1.35 identity, linear dependence | Intermediate |
| 16 | [[rudin-ch1-ex-16]] | Equidistant locus $\lvert \mathbf{z}-\mathbf{x} \rvert = \lvert \mathbf{z}-\mathbf{y} \rvert = r$ | Orthogonality, dimension $k \ge 3, 2, 1$ | Advanced |
| 17 | [[rudin-ch1-ex-17]] | Parallelogram law in $\mathbb{R}^k$ | Inner-product expansion, geometry | Foundational |
| 18 | [[rudin-ch1-ex-18]] | Nonzero orthogonal vector for $k \ge 2$ | Coordinate swap, $k = 1$ failure | Foundational |
| 19 | [[rudin-ch1-ex-19]] | Apollonius sphere $\lvert \mathbf{x}-\mathbf{a} \rvert = 2\lvert \mathbf{x}-\mathbf{b} \rvert$ | Completing the square in $\mathbb{R}^k$ | Intermediate |
| 20 | [[rudin-ch1-ex-20]] | Dedekind cuts without property (III) | LUB property, $0^\#$, failure of (A5) | Advanced |

---

## 3. Diagnostic Checkpoints

:::quick-check[True or False: Under the lexicographic order on $\mathbb{C}$, the bounded subset $E = \{a + bi : a = 0,\, b \in \mathbb{R}\}$ has a least upper bound in $\mathbb{C}$.]{answer="false"}
False. Every $c + di$ with $c > 0$ is an upper bound of $E$, yet no $0 + di$ can bound $0 + (d+1)i$ above, and for any $c + di$ with $c > 0$, $(c/2) + 0i$ is a strictly smaller upper bound ([[rudin-ch1-ex-09]]).
:::

:::quick-check[True or False: If property (III) is omitted from the definition of a Dedekind cut, the resulting ordered set loses the least-upper-bound property before addition is even considered.]{answer="false"}
False. The ordered set still satisfies the least-upper-bound property (the supremum of any nonempty bounded-above family is still its union $\bigcup \alpha$); what fails is additive inverse axiom (A5) with respect to the new zero $0^\# = \{r \in \mathbb{Q} : r \le 0\}$ ([[rudin-ch1-ex-20]]).
:::

---

## 4. Warm-Up Drills Before Rudin Problems (Inspired by Silvia Problem Set A)

:::question[Warm-Up Drills Before Rudin Problems (Inspired by Silvia Problem Set A)]{foldable}
Test your mastery of Chapter 1 fundamentals with these eight warm-up drills adapted from Silvia Section 1.5 (pp. 43–48):

1. **Finite field table check (Silvia #1):** On $F = \{r, q, p\}$ with additive identity $r$, multiplicative identity $q$, $p \oplus p = q$, and $p \otimes p = q$, simplify $(r \oplus q) \otimes (p \oplus p^{-1})$. Answer: :cloze[$q$]{hint="r + q = q, and p^{-1} = p gives p + p = q"}.
2. **Ordered-field product inequality (Silvia #6b):** In an ordered field $F$, if $0 < a < b$ and $0 < c < d$, applying Proposition 1.18(b) twice gives $ac < bc$ and $bc < bd$; hence :cloze[$ac < bd$]{hint="apply transitivity of <"}.
3. **Obstruction to ordering (Silvia #20):** Why can $\mathbb{C}$ never be made into an ordered field? Because $i \neq 0$ satisfies $i^2 = -1 < 0$, contradicting :cloze[$x^2 > 0$ for all $x \neq 0$]{hint="Proposition 1.18(d) in every ordered field"}.
4. **Alternating sequence bounds (Silvia #8a):** Find $\sup S_1$ and $\inf S_1$ for $S_1 = \{(n + (-1)^n)/n \mid n \in \mathbb{N}\}$. Answer: :cloze[$\sup = 3/2,\ \inf = 0$]{hint="maximum at n = 2, minimum at n = 1"}.
5. **Sum of reciprocals (Silvia #8c):** Find $\sup S_2$ and $\inf S_2$ for $S_2 = \{1/m + 1/n \mid m, n \in \mathbb{N}\}$. Answer: :cloze[$\sup = 2,\ \inf = 0$]{hint="attained at m = n = 1; approaches 0 by the Archimedean property"}.
6. **Rational function on an open interval (Silvia #8g):** Find $\sup S_3$ and $\inf S_3$ for $S_3 = \{x + 1/x \mid 1/2 < x < 2\}$. Answer: :cloze[$\sup = 5/2,\ \inf = 2$]{hint="use (x - 1)^2 >= 0 for min and (x - 1/2)(x - 2) < 0 for upper bound"}.
7. **Complex perpendicular bisector (Silvia #24b):** Describe the set $\{z \in \mathbb{C} \mid |(z - 3)/(z + 2)| = 1\}$ geometrically. Answer: :cloze[vertical line $\operatorname{Re}(z) = 1/2$]{hint="perpendicular bisector of -2 and 3"}.
8. **Complex ellipse (Silvia #24g):** Describe the set $\{z \in \mathbb{C} \mid |z - 2| + |z + 2| = 5\}$ geometrically. Answer: :cloze[ellipse with foci $\pm 2$ and major axis $5$]{hint="focal distance 4 < 5, semiminor axis 3/2"}.
:::
