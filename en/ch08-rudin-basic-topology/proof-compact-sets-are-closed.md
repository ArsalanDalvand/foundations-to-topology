---
uid: MK-A8F639
kind: proof
subtype: rigorous
slug: proof-compact-sets-are-closed
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۴ — برهان بسته بودن مجموعه‌های فشرده
title_en: 2.34 — Proof That Compact Sets Are Closed
aliases:
  - Proof of Rudin Theorem 2.34
slogan_fa: جداسازی هر نقطهٔ بیرونی از نقاط مجموعهٔ فشرده با همسایگی‌های مجزا و استخراج زیرپوشش متناهی
slogan_en: Separating an exterior point from every point of K via disjoint neighborhoods and taking a finite subcover.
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
  - topological
is_constructive: false
sources:
  - rudin-pma-3e#Sec2.34:p37
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_proves:
  - theorem-compact-sets-are-closed
rel_requires:
  - theorem-compact-sets-are-closed
  - neighborhoods-limit-points-and-open-closed-sets
  - neighborhoods-open-and-infinite-limit-points
  - open-closed-duality-and-arbitrary-unions
tags:
  - compactness
  - closed-sets
  - hausdorff-separation
  - rudin
  - stage1-english
---

:::abstract[Proof Roadmap and Motivation]
* **Primary strategy:** Direct proof showing that the complement $K^c$ is open in $X$, then invoking open–closed duality ([[open-closed-duality-and-arbitrary-unions]]).
* **Three-line roadmap:** Fix $p \in K^c$ and separate $p$ from each $q \in K$ by disjoint neighborhoods $V_q, W_q$ of radius $< \frac{1}{2}d(p, q)$ $\leftarrow$ extract a finite subcover $K \subseteq W_{q_1} \cup \dots \cup W_{q_n}$ $\leftarrow$ intersect the finitely many $V_{q_i}$ to obtain a neighborhood of $p$ inside $K^c$.
* **Motivation:** A metric separates any two points locally, and compactness turns infinitely many pairwise separations into a single global separation between $p$ and all of $K$.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.34)

:::::proof[Verbatim Proof of Rudin Theorem 2.34]

::::step[Step 1: Separate an Exterior Point from Each Point of K]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets"}
Let $K$ be a compact subset of a metric space $X$ ($H1$). We shall prove that the complement $K^c$ is an open subset of $X$.

Suppose $p \in X$ and $p \notin K$. For each $q \in K$, we have $p \neq q$, so $d(p, q) > 0$. Let $V_q$ and $W_q$ be neighborhoods of $p$ and $q$, respectively, of radius less than $\frac{1}{2} d(p, q)$ (Definition 2.18(a), [[neighborhoods-limit-points-and-open-closed-sets]]).

:::warrant[Why are the neighborhoods around p and q disjoint?]
Suppose $x \in V_q \cap W_q$. Then $d(p, x) < \frac{1}{2}d(p, q)$ and $d(x, q) < \frac{1}{2}d(p, q)$. By the triangle inequality ([[metric-spaces-and-standard-examples]]),
$$
d(p, q) \le d(p, x) + d(x, q) < \frac{1}{2}d(p, q) + \frac{1}{2}d(p, q) = d(p, q),
$$
a contradiction. Thus $V_q \cap W_q = \emptyset$ for every $q \in K$.
:::
::::

::::step[Step 2: Extract a Finite Subcover of K]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points"}
By Theorem 2.19 ([[neighborhoods-open-and-infinite-limit-points]]), each neighborhood $W_q$ is an open subset of $X$, and since $q \in W_q$ for every $q \in K$, the family $\{W_q \mid q \in K\}$ is an open cover of $K$.

Since $K$ is compact ($H2$), there are finitely many points $q_1, \dots, q_n$ in $K$ such that
$$
K \subseteq W_{q_1} \cup \dots \cup W_{q_n} = W.
$$
::::

::::step[Step 3: Intersect the Corresponding Neighborhoods of p]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions"}
Define
$$
V = V_{q_1} \cap \dots \cap V_{q_n}.
$$
Because $V$ is a finite intersection of neighborhoods of $p$ (each open by Theorem 2.19), $V$ is a neighborhood of $p$ (of radius equal to the minimum of the finitely many radii of $V_{q_1}, \dots, V_{q_n}$). Moreover, $V$ does not intersect $W$.

:::warrant[Why does V miss W, and what if K is empty?]
If $x \in V \cap W$, then $x \in W_{q_i}$ for some $i \in \{1, \dots, n\}$ and simultaneously $x \in V \subseteq V_{q_i}$, contradicting $V_{q_i} \cap W_{q_i} = \emptyset$. In the degenerate case $K = \emptyset$, $K^c = X$ is already open without needing any $q_i$.
:::
::::

::::step[Step 4: Conclude the Complement Is Open and K Is Closed]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions" proves="G"}
Since $K \subseteq W$ and $V \cap W = \emptyset$, it follows that $V \subseteq K^c$. Thus $p$ is an interior point of $K^c$.

Because $p \in K^c$ was arbitrary, $K^c$ is open in $X$. By Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]), $K$ is closed in $X$, establishing ($G$). $\blacksquare$
::::

::::step[Distractor: Intersect All Neighborhoods Without Using Compactness]{distractor reason="An infinite intersection of open neighborhoods of p need not contain any open neighborhood of p; for example, the intersection of (-1/n, 1/n) is the singleton zero, which is not open."}
Skip the finite subcover step and set $V = \bigcap_{q \in K} V_q$ directly, claiming that $V$ is a neighborhood of $p$ disjoint from $K$.
::::

:::::

---

* **Nature of proof:** Non-constructive in general (the finite subcover $W_{q_1}, \dots, W_{q_n}$ is guaranteed by compactness rather than explicitly computed).
