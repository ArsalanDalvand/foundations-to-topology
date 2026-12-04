---
uid: MK-X647QK
kind: problem
subtype: university_proof
slug: rudin-ch2-ex-25
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تمرین ۲.۲۵ رودین — پایهٔ شمارا و جدایی‌پذیری هر فضای متری فشرده
title_en: Rudin Ex. 2.25 — Countable Base and Separability of Compact Metric Spaces
aliases: []
slogan_fa: اثبات وجود پایهٔ شمارا و در نتیجه جدایی‌پذیری هر فضای متری فشرده از راه پوشش‌های متناهی با شعاع ۱/n
slogan_en: Every compact metric space has a countable base (via finite 1/n-covers) and is therefore separable
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - rudin-pma-3e#Ex2.25:p45
authors:
  - human:arsalan-dalvand
created: '2026-12-04T15:20:00Z'
updated: '2026-12-04T15:20:00Z'
rel_requires:
  - open-covers-and-compact-sets
  - neighborhoods-open-and-infinite-limit-points
  - neighborhoods-limit-points-and-open-closed-sets
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
  - rudin-ch2-ex-23
rel_applies_theorem:
  - open-covers-and-compact-sets
  - neighborhoods-open-and-infinite-limit-points
  - countable-union-and-countability-of-q
  - archimedean-property-and-density-of-q
rel_uses_technique:
  - strategy-proving-existential-goals
  - strategy-proving-universal-goals
tags:
  - compactness
  - countable-base
  - separable-space
  - metric-spaces
  - rudin-ch2
  - stage1-english
---

:::question[Exercise 2.25 — Countable Base and Separability of Compact Metric Spaces]{#problem}
Prove that every compact metric space $K$ has a countable base, and that $K$ is therefore separable.

*Hint:* For every positive integer $n$, there are finitely many neighborhoods of radius $1/n$ whose union covers $K$.
:::

:::hint[Hint 1: Framing & Setup]{#tier-1 tier=1 foldable}
For each positive integer $n \in \mathbb{N}$, consider the open cover $\mathcal{U}_n = \{N_{1/n}(p) : p \in K\}$ of $K$. By compactness ([[open-covers-and-compact-sets|Rudin Definition 2.32]]), $\mathcal{U}_n$ admits a finite subcover indexed by a finite subset $F_n \subseteq K$.
:::

:::hint[Hint 2: Key Idea & Tools]{#tier-2 tier=2 foldable}
Two complementary paths complete the proof cleanly:
1. Directly, the collection $\mathcal{B}_0 = \{N_{1/n}(p) : n \in \mathbb{N},\; p \in F_n\}$ is already a countable base for $K$ (given $x \in G$ with $G$ open and $N_\varepsilon(x) \subseteq G$, pick $n > 2/\varepsilon$ and $p \in F_n$ with $x \in N_{1/n}(p)$, so $x \in N_{1/n}(p) \subseteq N_\varepsilon(x) \subseteq G$); and any metric space with a countable base is separable (pick one point from each nonempty basic open set).
2. Equivalently, $D = \bigcup_{n=1}^\infty F_n$ is a countable dense subset of $K$ (proving separability), and [[rudin-ch2-ex-23]] then gives the countable base $\{N_r(p) : p \in D,\; r \in \mathbb{Q}_+\}$.
:::

:::hint[Hint 3: Proof Skeleton]{#tier-3 tier=3 foldable}
1. For each $n \in \mathbb{N}$, extract a finite subset $F_n \subseteq K$ such that $K = \bigcup_{p \in F_n} N_{1/n}(p)$ by compactness and Rudin Theorem 2.19.
2. Verify $\mathcal{B}_0 = \{N_{1/n}(p) : n \in \mathbb{N},\; p \in F_n\}$ is an at most countable collection of open sets forming a base for $K$ via the triangle inequality ($1/n + 1/n < \varepsilon$).
3. Prove the general implication "countable base $\implies$ separable" (picking one point per nonempty basic open set), and also verify directly that $D = \bigcup_{n=1}^\infty F_n$ is a countable dense subset of $K$ (noting how [[rudin-ch2-ex-23]] applies to $D$ as well).
:::

::::::solution[Complete Rigorous Solution]{#solution foldable}

:::::proof[Compact Metric Spaces Have a Countable Base and Are Separable]{#proof-ex25}

::::step[Step 1: Extract Finite $1/n$-Covers via Compactness]{#step-1 cites="open-covers-and-compact-sets,neighborhoods-open-and-infinite-limit-points"}
Let $(K, d)$ be a compact metric space. (As in Exercises 2.22–2.24, if $K = \emptyset$ then $\emptyset$ is vacuously an at most countable base and dense subset; if $K$ is finite and nonempty, "countable" means "at most countable," while for infinite $K$ both the base and dense subset constructed below are countably infinite. Henceforth assume $K \neq \emptyset$.)

For each positive integer $n \in \mathbb{N}$ ($n = 1, 2, 3, \dots$), consider the collection of neighborhoods

$$
\mathcal{U}_n = \{ N_{1/n}(p) : p \in K \}.
$$

By [[neighborhoods-open-and-infinite-limit-points|Rudin Theorem 2.19]], every $N_{1/n}(p)$ is an open subset of $K$. Since $p \in N_{1/n}(p)$ for every $p \in K$, we have $K = \bigcup_{p \in K} N_{1/n}(p)$, so $\mathcal{U}_n$ is an open cover of $K$. Because $K$ is compact ([[open-covers-and-compact-sets|Rudin Definition 2.32]]), $\mathcal{U}_n$ contains a finite subcover: there exists a finite subset $F_n \subseteq K$ such that

$$
K = \bigcup_{p \in F_n} N_{1/n}(p).
$$
::::

::::step[Step 2: Construct a Countable Base Directly from the Finite Covers]{#step-2 uses="step-1" cites="countable-union-and-countability-of-q,archimedean-property-and-density-of-q,neighborhoods-limit-points-and-open-closed-sets"}
Define

$$
\begin{aligned}
\mathcal{B}_0 &= \{ N_{1/n}(p) : n \in \mathbb{N},\; p \in F_n \} \\
              &= \bigcup_{n=1}^\infty \{ N_{1/n}(p) : p \in F_n \}.
\end{aligned}
$$

Each member of $\mathcal{B}_0$ is an open subset of $K$ ([[neighborhoods-open-and-infinite-limit-points|Rudin Theorem 2.19]]). Since each $\{N_{1/n}(p) : p \in F_n\}$ is finite and $\mathcal{B}_0$ is a countable union of finite sets, [[countable-union-and-countability-of-q|Rudin Theorem 2.12 Corollary]] shows that $\mathcal{B}_0$ is at most countable.

To verify that $\mathcal{B}_0$ is a base for $K$ ([[rudin-ch2-ex-23|Exercise 2.23]]), let $x \in K$ and let $G \subseteq K$ be an open set with $x \in G$. Because $G$ is open, $x$ is an interior point of $G$ ([[neighborhoods-limit-points-and-open-closed-sets|Rudin Definition 2.18(e)–(f)]]), so there exists $\varepsilon > 0$ such that $N_\varepsilon(x) \subseteq G$. By the Archimedean property ([[archimedean-property-and-density-of-q|Rudin Theorem 1.20(a)]]), choose $n \in \mathbb{N}$ such that $n > 2/\varepsilon$, so that

$$
\frac{2}{n} < \varepsilon.
$$

Because $K = \bigcup_{p \in F_n} N_{1/n}(p)$, there exists $p \in F_n$ such that $x \in N_{1/n}(p)$, meaning $d(x, p) < 1/n$. For every $y \in N_{1/n}(p)$, the triangle inequality gives

$$
d(y, x) \le d(y, p) + d(p, x) < \frac{1}{n} + \frac{1}{n} = \frac{2}{n} < \varepsilon,
$$

so $y \in N_\varepsilon(x) \subseteq G$. Hence $x \in N_{1/n}(p) \subseteq N_\varepsilon(x) \subseteq G$, with $N_{1/n}(p) \in \mathcal{B}_0$. Therefore $\mathcal{B}_0$ is a countable base for $K$.
::::

::::step[Step 3: Deduce Separability ("Therefore $K$ Is Separable")]{#step-3 uses="step-2" cites="neighborhoods-limit-points-and-open-closed-sets,countable-union-and-countability-of-q,archimedean-property-and-density-of-q"}
We deduce separability in two equivalent ways:

1. **General implication from any countable base:** Let $\{V_m\}$ be any countable (at most countable) base for $K$. From each nonempty $V_m$, pick one point $q_m \in V_m$, and let $D_0 = \{q_m : V_m \neq \emptyset\}$. Because there is a surjection from the index set onto $D_0$, $D_0$ is at most countable. Given any $x \in K$ and any $r > 0$, the neighborhood $N_r(x)$ is open and contains $x$, so by the base property there exists $m$ with $x \in V_m \subseteq N_r(x)$. In particular $V_m \neq \emptyset$, so $q_m \in D_0 \cap N_r(x)$. Thus every $x \in K$ is either in $D_0$ (if $x = q_m$) or a limit point of $D_0$ (if $x \neq q_m$ for all $r > 0$), so $D_0$ is dense in $K$ by [[neighborhoods-limit-points-and-open-closed-sets|Rudin Definition 2.18(j)]].
2. **Explicitly from the centers $D = \bigcup_{n=1}^\infty F_n$:** Setting $D = \bigcup_{n=1}^\infty F_n$, each $F_n$ is finite, so $D$ is at most countable by Rudin Theorem 2.12 Corollary. Given $x \in K$ and $r > 0$, choose $n \in \mathbb{N}$ with $1/n < r$; since $K = \bigcup_{p \in F_n} N_{1/n}(p)$, there is $p \in F_n \subseteq D$ with $d(x, p) < 1/n < r$, proving $D$ is dense in $K$. (Conversely, applying [[rudin-ch2-ex-23]] to $D$ also produces the countable base $\{N_r(p) : p \in D,\; r \in \mathbb{Q}_+\}$, which is countably infinite whenever $K$ is infinite; similarly, if $K$ is infinite then $D$ cannot be finite—otherwise taking $x \in K \setminus D$ and $1/n < \min_{y \in D} d(x, y)$ gives a contradiction—so $D$ is countably infinite.)

In either formulation, $K$ is separable.
::::

:::::

::::::

:::pitfall[Common Pitfalls & Edge Cases]
1. **Using $1/n < \varepsilon$ instead of $2/n < \varepsilon$ in Step 2:** If $x \in N_{1/n}(p)$ with $1/n < \varepsilon$, a point $y \in N_{1/n}(p)$ can be at distance up to $2/n$ from $x$, which may lie outside $N_\varepsilon(x) \subseteq G$. Requiring $2/n < \varepsilon$ guarantees $N_{1/n}(p) \subseteq N_\varepsilon(x) \subseteq G$.
2. **Leaving the word "therefore" unjustified:** Rudin writes "has a countable base, and that $K$ is *therefore* separable." Even if you construct a countable dense set $D = \bigcup_{n=1}^\infty F_n$ directly, also proving the short general step "countable base $\implies$ separable" explains *why* separability follows from the countable base itself (and pairing with [[rudin-ch2-ex-23]] shows the two properties are equivalent in metric spaces).
3. **Finite compact spaces:** A finite metric space $K$ is compact and has a finite base and finite dense subset $D = K$; it has no countably infinite subset, so Rudin's "countable" in Exercise 2.25 includes finite spaces ("at most countable"), while for every infinite compact metric space both $D$ and the rational-radius base from Exercise 2.23 are genuinely countably infinite.
:::

:::remark[Big-Picture Insight & Connections]
Comparing Exercises 2.24 and 2.25 reveals a beautiful structural symmetry:
* In [[rudin-ch2-ex-24]], **limit-point compactness** (every infinite subset has a limit point) produces finite $1/n$-covers greedily by contradiction.
* In Exercise 2.25, **compactness** (every open cover has a finite subcover) produces finite $1/n$-covers immediately from the definition.
In both cases, finite $1/n$-covers imply **separability** and a **countable base**, which together with [[rudin-ch2-ex-23]] complete the circle in Exercise 2.26 showing that limit-point compactness and compactness coincide for metric spaces!
:::
