---
uid: MK-KCR5YZ
kind: proof
subtype: rigorous
slug: proof-heine-borel
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۱ — برهان قضیهٔ هاینه بورل
title_en: 2.41 — Proof of the Heine-Borel Theorem
aliases:
  - Proof of Rudin Theorem 2.41
slogan_fa: اثبات چرخهٔ هم‌ارزی سه شرط در فضای اقلیدسی با تکیه بر فشردگی k-سلول‌ها و زیرمجموعه‌های بسته
slogan_en: Proving the equivalence cycle (a) => (b) => (c) => (a) using k-cell compactness and closed subsets
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: procedural
dok: 3
verification_tier: L0_schema
proof_methods:
  - direct
  - contradiction
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.41:p40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-heine-borel
rel_requires:
  - theorem-heine-borel
  - theorem-k-cells-are-compact
  - closed-subsets-of-compact-sets
  - infinite-subsets-of-compact-sets
  - neighborhoods-open-and-infinite-limit-points
tags:
  - heine-borel
  - compactness
  - equivalence-cycle
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Three-step cyclic implication $(a) \implies (b) \implies (c) \implies (a)$ (Rudin Theorem 2.41, p. 40).
* **Three-line roadmap:** Enclose a closed bounded set $E \subseteq \mathbb{R}^k$ in a compact $k$-cell to get $(a) \implies (b)$ $\leftarrow$ cite Rudin Theorem 2.37 for $(b) \implies (c)$ $\leftarrow$ prove $(c) \implies (a)$ by contrapositive, constructing an infinite subset $S \subseteq E$ with no limit point in $E$ whenever $E$ fails to be bounded or closed.
* **Motivation:** Unboundedness lets points escape to infinity ($|\mathbf{x}_n| > n$), while failure to be closed lets points converge toward a missing limit point $\mathbf{x}_0 \notin E$; either failure destroys condition (c).
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.41, p. 40)

:::::proof[Equivalence Cycle Proof of the Heine-Borel Theorem]

::::step[Step 1: Prove Closed and Bounded Implies Compact]{uses="H1" cites="theorem-k-cells-are-compact,closed-subsets-of-compact-sets"}
Suppose $E \subseteq \mathbb{R}^k$ ($H1$) satisfies (a), i.e., $E$ is closed and bounded. Since $E$ is bounded, there exists $M > 0$ such that $|\mathbf{x}| \le M$ for all $\mathbf{x} \in E$, hence $E \subseteq I$ for the $k$-cell $I = [-M, M]^k$.

By [[theorem-k-cells-are-compact]] (Rudin Theorem 2.40), $I$ is compact. Since $E$ is a closed subset of the compact set $I$, [[closed-subsets-of-compact-sets]] (Rudin Theorem 2.35) shows that $E$ is compact. Thus $(a) \implies (b)$.
::::

::::step[Step 2: Prove Compact Implies Limit-Point Compact]{uses="H1" cites="infinite-subsets-of-compact-sets"}
Suppose $E \subseteq \mathbb{R}^k$ ($H1$) satisfies (b), i.e., $E$ is compact. By [[infinite-subsets-of-compact-sets]] (Rudin Theorem 2.37), every infinite subset of $E$ has a limit point in $E$. Thus $(b) \implies (c)$.
::::

::::step[Step 3: Prove Condition c Implies Bounded]{uses="H1"}
We prove the contrapositive: suppose $E \subseteq \mathbb{R}^k$ ($H1$) is not bounded. Then for each positive integer $n$, $E$ contains a point $\mathbf{x}_n$ with

$$
|\mathbf{x}_n| > n \qquad (n = 1, 2, 3, \dots).
$$

The set $S$ consisting of these points $\mathbf{x}_n$ is infinite and has no limit point in $\mathbb{R}^k$ (any ball $N_1(\mathbf{y})$ contains only points with $|\mathbf{x}| < |\mathbf{y}| + 1$, hence at most finitely many $\mathbf{x}_n$), so $S$ has no limit point in $E$. Thus $(c)$ implies that $E$ is bounded.
::::

::::step[Step 4: Prove Condition c Implies Closed and Complete the Cycle]{uses="H1" cites="neighborhoods-open-and-infinite-limit-points" proves="G"}
Suppose $E \subseteq \mathbb{R}^k$ ($H1$) is not closed. Then there is a point $\mathbf{x}_0 \in \mathbb{R}^k$ which is a limit point of $E$ but not a point of $E$. For $n = 1, 2, 3, \dots$, there are points $\mathbf{x}_n \in E$ such that $|\mathbf{x}_n - \mathbf{x}_0| < 1/n$.

Let $S$ be the set of these points $\mathbf{x}_n$. Then $S$ is infinite (otherwise $|\mathbf{x}_n - \mathbf{x}_0|$ would have a constant positive value for infinitely many $n$), and $\mathbf{x}_0$ is a limit point of $S$. Moreover, $S$ has no other limit point in $\mathbb{R}^k$: for any $\mathbf{y} \in \mathbb{R}^k$ with $\mathbf{y} \neq \mathbf{x}_0$,

$$
\begin{aligned}
|\mathbf{x}_n - \mathbf{y}| &\ge |\mathbf{x}_0 - \mathbf{y}| - |\mathbf{x}_n - \mathbf{x}_0| \\
&\ge |\mathbf{x}_0 - \mathbf{y}| - \frac{1}{n} \ge \frac{1}{2}|\mathbf{x}_0 - \mathbf{y}|
\end{aligned}
$$

for all but finitely many $n$. By [[neighborhoods-open-and-infinite-limit-points]] (Rudin Theorem 2.20), $\mathbf{y}$ is not a limit point of $S$. Since $\mathbf{x}_0 \notin E$, $S$ has no limit point in $E$. Hence $(c)$ implies $E$ is closed, completing $(c) \implies (a)$ and establishing ($G$). $\blacksquare$

:::warrant[Why must the set S in Step 4 be infinite?]
Because $\mathbf{x}_0 \notin E$, every $\mathbf{x}_n \in E$ satisfies $|\mathbf{x}_n - \mathbf{x}_0| > 0$. If $S$ were finite, then $r = \min_{\mathbf{x} \in S} |\mathbf{x} - \mathbf{x}_0|$ would be strictly positive, making $|\mathbf{x}_n - \mathbf{x}_0| < 1/n$ impossible once $1/n < r$.
:::
::::

::::step[Distractor: Claim Closed and Bounded Implies Compact in Any Metric Space]{distractor reason="Step 1 uses the fact that every bounded subset of R^k lies inside a compact k-cell; general metric spaces lack compact k-cells."}
Since every closed subset of a bounded metric space is compact, Step 1 holds verbatim in any metric space $(X, d)$ without using $\mathbb{R}^k$.
::::

:::::

---

* **Nature of proof:** Non-constructive equivalence cycle combining a direct compactness transfer ($(a) \implies (b) \implies (c)$) with contrapositive sequence constructions ($(c) \implies (a)$).
