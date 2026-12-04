---
uid: MK-DW8ACK
kind: proof
subtype: rigorous
slug: proof-k-cells-are-compact
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۰ — برهان فشرده بودن هر k-سلول با دو نیم کردن پی‌درپی
title_en: 2.40 — Proof That Every k-Cell Is Compact
aliases:
  - Proof of Rudin Theorem 2.40
slogan_fa: برهان خلف با افراز پی‌درپی k-سلول به زیرسلول‌های تودرتو و تناقض با پوشش یک نقطهٔ مشترک
slogan_en: Proof by contradiction via repeated bisection into nested k-cells contradicting a single covering open set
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
  - contradiction
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.40:p39-40
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-k-cells-are-compact
rel_requires:
  - theorem-k-cells-are-compact
  - nested-intervals-and-k-cells
  - archimedean-property-and-density-of-q
tags:
  - k-cells
  - compactness
  - bisection
  - proof-by-contradiction
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Proof by contradiction combined with repeated dyadic bisection into $2^k$ congruent subcells (Rudin Theorem 2.40, pp. 39–40).
* **Three-line roadmap:** Assume an open cover $\{G_\alpha\}$ of $I$ has no finite subcover $\leftarrow$ repeatedly bisect into nested subcells $I \supseteq I_1 \supseteq I_2 \supseteq \cdots$ none of which admits a finite subcover, with diameter $\le 2^{-n}\delta$ $\leftarrow$ trap a common point $\mathbf{x}^* \in \bigcap I_n$ inside one open set $G_\alpha$, forcing $I_n \subseteq G_\alpha$ for large $n$.
* **Motivation:** If a box cannot be finitely covered, neither can at least one of its $2^k$ halves; repeating this shrinks the un-coverable box to a single point whose open neighborhood swallows $I_n$ whole.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.40, pp. 39–40)

:::::proof[Bisection Proof That Every k-Cell Is Compact]

::::step[Step 1: Bound Distances Inside the k-Cell]{uses="H1" cites="euclidean-space-inner-product-and-norm"}
Let $I$ be the $k$-cell ($H1$) consisting of all points $\mathbf{x} = (x_1, \dots, x_k)$ such that $a_j \le x_j \le b_j$ ($1 \le j \le k$). Put

$$
\delta = \left\{ \sum_{j=1}^{k} (b_j - a_j)^2 \right\}^{1/2}.
$$

Then by the Euclidean norm ([[euclidean-space-inner-product-and-norm]]), $|\mathbf{x} - \mathbf{y}| \le \delta$ whenever $\mathbf{x} \in I$ and $\mathbf{y} \in I$.
::::

::::step[Step 2: Assume No Finite Subcover and Bisect Once]{uses="H1" cites="open-covers-and-compact-sets"}
Suppose, to get a contradiction, that there exists an open cover $\{G_\alpha\}$ of $I$ ([[open-covers-and-compact-sets]]) which contains no finite subcover of $I$.

Put $c_j = (a_j + b_j)/2$ for $1 \le j \le k$. The intervals $[a_j, c_j]$ and $[c_j, b_j]$ determine $2^k$ $k$-cells $Q_i$ whose union is $I$. At least one of these sets $Q_i$, call it $I_1$, cannot be covered by any finite subcollection of $\{G_\alpha\}$ (otherwise taking the union of those $2^k$ finite subcollections would cover $I$).
::::

::::step[Step 3: Construct a Nested Sequence of Uncoverable Subcells]{uses="H1"}
Subdivide $I_1$ in the same way and continue the process inductively. We obtain a sequence $\{I_n\}$ of $k$-cells with the following properties:

1. $I \supseteq I_1 \supseteq I_2 \supseteq I_3 \supseteq \cdots$;
2. $I_n$ is not covered by any finite subcollection of $\{G_\alpha\}$;
3. if $\mathbf{x} \in I_n$ and $\mathbf{y} \in I_n$, then $|\mathbf{x} - \mathbf{y}| \le 2^{-n}\delta$.

:::warrant[Why does each subdivision halve the diameter bound?]
At each stage, every coordinate interval $[a_j, b_j]$ is replaced by a subinterval of length $(b_j - a_j)/2$. After $n$ stages each edge has length $2^{-n}(b_j - a_j)$, so the diagonal length is $\bigl\{\sum_{j=1}^{k} (2^{-n}(b_j - a_j))^2\bigr\}^{1/2} = 2^{-n}\delta$.
:::
::::

::::step[Step 4: Locate a Common Point and an Open Neighborhood]{uses="H1" cites="nested-intervals-and-k-cells"}
By property (1) and [[nested-intervals-and-k-cells]] (Rudin Theorem 2.39), there is a point $\mathbf{x}^*$ which lies in every $I_n$.

Since $\{G_\alpha\}$ covers $I$, there is some index $\alpha$ such that $\mathbf{x}^* \in G_\alpha$. Because $G_\alpha$ is open, there exists $r > 0$ such that $|\mathbf{y} - \mathbf{x}^*| < r$ implies $\mathbf{y} \in G_\alpha$.
::::

::::step[Step 5: Trap a Small Subcell Inside One Open Set and Contradict]{uses="H1" cites="archimedean-property-and-density-of-q" proves="G"}
Choose $n$ so large that $2^{-n}\delta < r$. Such an $n$ exists, for otherwise $2^n \le \delta/r$ for all positive integers $n$, which is absurd since $\mathbb{R}$ is archimedean ([[archimedean-property-and-density-of-q]], using $n < 2^n$).

For this $n$, property (3) implies that every $\mathbf{y} \in I_n$ satisfies $|\mathbf{y} - \mathbf{x}^*| \le 2^{-n}\delta < r$, hence $\mathbf{y} \in G_\alpha$. Thus $I_n \subseteq G_\alpha$, contradicting property (2) since $\{G_\alpha\}$ covers $I_n$ with a single set. This completes the proof of ($G$). $\blacksquare$
::::

::::step[Distractor: Claim Every Subcell Lacks a Finite Subcover]{distractor reason="Only at least one of the 2^k subcells must fail to have a finite subcover; the remaining subcells might already be covered by finitely many sets."}
Because $I$ has no finite subcover, every one of its $2^k$ subcells $Q_i$ must also fail to have a finite subcover, so we may pick $I_1 = Q_1$ arbitrarily.
::::

:::::

---

* **Nature of proof:** Non-constructive proof by contradiction (uses the nested $k$-cell theorem and choice of an uncoverable subcell at each step without exhibiting an explicit finite subcover).
