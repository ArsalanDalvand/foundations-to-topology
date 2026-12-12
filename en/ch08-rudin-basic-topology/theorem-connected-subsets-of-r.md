---
uid: MK-T8EKSV
kind: assertion
subtype: theorem
slug: theorem-connected-subsets-of-r
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۷ — قضیهٔ مشخصه‌سازی زیرمجموعه‌های همبند خط حقیقی
title_en: 2.47 — Theorem Connected Subsets of R Are Intervals (Theorem 2.47)
aliases: []
slogan_fa: زیرمجموعه‌ای از اعداد حقیقی همبند است اگر و تنها اگر خاصیت میانی بازه‌ها را داشته باشد
slogan_en: A subset E of R is connected iff whenever x, y in E and x < z < y, then z in E
msc_primary: '54D05'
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
  - rudin-pma-3e#Sec2.47:p43
  - silvia-companion-1999#Sec3.3.5:p111-113
  - su-real-analysis-lectures#Lec14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T10:45:00Z'
rel_requires:
  - separated-sets-and-connectedness
tags:
  - connectedness
  - intervals
  - completeness
  - real-line
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
In a general metric space, checking connectedness requires ruling out all decompositions into separated subsets ([[separated-sets-and-connectedness]]). Rudin Theorem 2.47 shows that on $\mathbb{R}^1$, connectedness simplifies to an order property. A subset is connected if and only if it has no gaps—that is, it is an interval.
:::

**In plain terms:** On a 1D line, you cannot detour around a hole. Therefore $E \subseteq \mathbb{R}^1$ is connected precisely when it is convex (an interval). Whenever $x, y \in E$, the whole segment between $x$ and $y$ stays in $E$.:sidenote[In higher dimensions $\mathbb{R}^k$ ($k \ge 2$), curves can bend around holes, so connected sets like circles or crescents need NOT be convex—even though every convex set in $\mathbb{R}^k$ remains connected.]

---

## 1. Formal Statement (Rudin Theorem 2.47)

:::theorem[Characterization of Connected Subsets of the Real Line]{#statement}
Let :hyp[$E$ be a subset of the real line $\mathbb{R}^1$]{#H1}. Then :goal[$E$ is connected if and only if $E$ has the following property: whenever $x \in E$, $y \in E$, and $x < z < y$, then $z \in E$]{#G} (Rudin Theorem 2.47, pp. 42–43).
:::

---

## 2. Convexity Intuition, Dimension Stress Test ($\mathbb{R}^2$ vs. $\mathbb{R}^1$), and Completeness

* **Complete list of connected subsets of $\mathbb{R}^1$:** The subsets satisfying the betweenness (1D convexity) property are precisely $\emptyset$, singletons $\{a\}$, bounded intervals $(a, b)$, $[a, b]$, $[a, b)$, $(a, b]$, rays $(-\infty, b)$, $(-\infty, b]$, $(a, \infty)$, $[a, \infty)$, and $\mathbb{R}^1$ itself.
* **Why $\mathbb{R}^1$ differs from $\mathbb{R}^2$:** In $\mathbb{R}^k$, every convex set is connected ([[rudin-ch2-ex-21]]), because straight line segments pull back connectedness from $[0, 1]$. For $k \ge 2$, however, **connected $\not\Rightarrow$ convex**: the unit circle $S^1 = \{(x, y) \mid x^2 + y^2 = 1\}$ and the L-shape $([0, 1] \times \{0\}) \cup (\{0\} \times [0, 1])$ in $\mathbb{R}^2$ are connected, yet neither contains the straight segment joining $(1, 0)$ to $(0, 1)$.:sidenote[Think of dimension 1 as having zero sideways room: the only continuous path from x to y in R is the straight interval between them, forcing connectedness and convexity to merge.]
* **Bridge to calculus:** Combined with the fact that continuous images of connected sets are connected, Theorem 2.47 is the topological engine behind the Intermediate Value Theorem.

| Hypothesis / Ambient Tested | What Breaks If Changed | Concrete Counterexample |
| :--- | :--- | :--- |
| Ambient space $\mathbb{R}^1$ ($H1$: completeness) | Order-convexity no longer implies connected | In $X = \mathbb{Q}$, $\mathbb{Q}$ is order-convex yet splits at $\sqrt{2}$ into separated sets |
| Dimension $k = 1$ ($\mathbb{R}^1$ vs. $\mathbb{R}^2$) | Connected sets need not be convex | In $\mathbb{R}^2$, the unit circle $S^1$ is connected yet not convex |
| Strict betweenness ($x < z < y$) | Degenerate sets still count as connected | $\emptyset$ and $\{a\}$ satisfy $x < z < y \implies z \in E$ vacuously and are connected |

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-connected-subsets-of-r]]
:::

:::tip[Exercises Solvable Up to This Point]
You have now completed the entire Rudin Chapter 2 theory arc! Finish connectedness Exercises 19–21: [[rudin-ch2-ex-19]], [[rudin-ch2-ex-20]], [[rudin-ch2-ex-21]], then review the full problem catalog in [[ch08-rudin-ch2-exercises-hub]] and take [[ch08-mock-midterm-exam]].
:::

:::tip[30-Second Takeaway]
In $\mathbb{R}^1$, connectedness is equivalent to the interval (betweenness/convexity) property: no point $z \in (x, y)$ can be missing. Completeness of $\mathbb{R}$ (via $\sup(A \cap [x, y])$) drives the converse, while in $\mathbb{R}^2$ connected sets like circles need no longer be convex.
:::
