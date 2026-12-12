---
uid: MK-P3KJCS
kind: assertion
subtype: theorem
slug: theorem-k-cells-are-compact
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۰ — قضیهٔ فشرده بودن هر k-سلول در فضای اقلیدسی
title_en: 2.40 — Every k-Cell Is Compact (Theorem 2.40)
aliases:
  - Rudin Theorem 2.40
  - Compactness of k-Cells
slogan_fa: هر k-سلول بسته در فضای اقلیدسی یک مجموعهٔ فشرده است
slogan_en: Every closed k-cell in R^k is compact
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.40:p39-40
  - su-real-analysis-lectures#Lec13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - nested-intervals-and-k-cells
tags:
  - k-cells
  - compactness
  - heine-borel
  - euclidean-space
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Every finite set is trivially compact ([[open-covers-and-compact-sets]]), yet proving that even a single infinite subset of $\mathbb{R}^k$ is compact demands completeness. Rudin Theorem 2.40 supplies that breakthrough: every closed $k$-cell $I = \prod_{j=1}^{k} [a_j, b_j]$ is compact, forging the exact bridge between abstract metric axioms and [[theorem-heine-borel]].
:::

**In plain terms:** A closed box in $\mathbb{R}^k$ has no open gaps and no runaway edges. Therefore, any infinite blanket of open sets covering it always trims down to finitely many patches.:sidenote[Think of a k-cell as a rigid coordinate container: because its sides are closed and finite, no point can sneak out toward infinity or toward a missing boundary face.]

---

## 1. Formal Statement (Rudin Theorem 2.40)

:::theorem[Every k-Cell Is Compact]{#statement}
Let :hyp[$k$ be a positive integer and let $I \subseteq \mathbb{R}^k$ be a $k$-cell consisting of all points $\mathbf{x} = (x_1, \dots, x_k)$ such that $a_j \le x_j \le b_j$ ($1 \le j \le k$)]{#H1}. Then :goal[$I$ is compact]{#G} (Rudin Theorem 2.40, p. 39).
:::

---

## 2. The Bridge from Metric Axioms to Heine–Borel

Why does Rudin isolate $k$-cells right before [[theorem-heine-borel]] and [[theorem-weierstrass-bolzano]]?:sidenote[General metric axioms only guarantee that compact sets are closed and bounded, never the reverse. Closed k-cells inject the completeness of R into Euclidean geometry.]

* **From metric axioms to boxes:** General metric axioms show that every compact set is closed ([[theorem-compact-sets-are-closed]]) and that closed subsets of compact sets stay compact ([[closed-subsets-of-compact-sets]]). Yet those axioms alone cannot build a *single* infinite compact set from scratch.
* **Why $k$-cells solve the problem:** Coordinate bounds $|x_j| \le M$ cut out a box $[-M, M]^k$ that splits cleanly into $2^k$ congruent subcells at its midpoints. Once [[nested-intervals-and-k-cells]] keeps those bisections nonempty, Theorem 2.40 makes every box $[-M, M]^k$ compact.
* **Immediate payoff:** Any closed and bounded set $E \subseteq \mathbb{R}^k$ sits inside some $[-M, M]^k$, turning $E$ into a closed subset of a compact $k$-cell—which immediately yields [[theorem-heine-borel]]. Watch the open-cover contrast interactively in [[open-cover-and-bisection-visual-lab]].

---

## 3. Hypothesis Stress Test and Converse Check

What happens if we replace even a single closed endpoint inequality $a_j \le x_j \le b_j$ by a half-open condition $a_j \le x_j < b_j$?:sidenote[A single half-open factor ruins compactness even if all remaining k-1 coordinates stay closed, because the missing boundary face lets an open cover shrink toward it forever.]

| Condition Changed | Status of Set | Explicit Counterexample / Behavior |
| :--- | :--- | :--- |
| Make one factor half-open ($[a, b)$) | Not closed, not compact | $J = [0, 1)$; open cover $\{(-1, 1 - 1/n)\}_{n \ge 2}$ has no finite subcover |
| Make $2$-cell half-open along one edge | Not closed, not compact | $J = [0, 1) \times [0, 1]$; cover $\{(-1, 1 - 1/n) \times (-1, 2)\}_{n \ge 2}$ escapes to $x_1 = 1$ |
| Drop boundedness on one coordinate | Closed, not bounded, not compact | $S = [0, \infty)$; open cover $\{(-1, n)\}_{n \ge 1}$ leaves tail uncovered |
| Restrict $k$-cell to rationals $\mathbb{Q}$ | Bounded, closed in $\mathbb{Q}$, not compact | $I \cap \mathbb{Q} = [0, 1] \cap \mathbb{Q}$; cuts around $\sqrt{2}/2$ escape finite subcovers |

**Is the converse true?** If $K \subseteq \mathbb{R}^k$ is compact, must $K$ be a $k$-cell? **No**—finite sets, closed Euclidean balls, and the Cantor set are all compact without being rectangular boxes. However, by [[theorem-heine-borel]], every compact subset of $\mathbb{R}^k$ is a closed subset of some $k$-cell.:sidenote[By Rudin Theorem 2.34, even a half-open cell fails compactness immediately because it is not closed in Euclidean space.]

---

## 4. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-k-cells-are-compact]]
:::

:::tip[30-Second Takeaway]
Rudin Theorem 2.40 is the bridge from abstract metric axioms to [[theorem-heine-borel]]: closed $k$-cells are the canonical infinite compact containers in $\mathbb{R}^k$. Dropping even one endpoint (such as a half-open interval) breaks closedness and opens an escape route that destroys compactness.
:::
