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
  - su-real-analysis-lectures#Lec12
  - bergman-m104-qa#bqa-41:p37
  - cummings-real-analysis#Sec5.4:p147-148
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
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
* **Primary strategy:** Show directly that the complement $K^c$ is open in $X$, then apply open–closed duality ([[open-closed-duality-and-arbitrary-unions]]).
* **Three-line roadmap:** Fix $p \in K^c$ and separate $p$ from each $q \in K$ by disjoint balls $V_q, W_q$ of radius $< \frac{1}{2}d(p, q)$ $\leftarrow$ extract a finite subcover $K \subseteq W_{q_1} \cup \dots \cup W_{q_n}$ $\leftarrow$ intersect the finitely many $V_{q_i}$ to get an open neighborhood of $p$ inside $K^c$.
:::

**In plain terms:** To prove $K$ is closed, stand at any outside point $p \notin K$ and try to draw an open bubble around $p$ that avoids all of $K$. You can easily separate $p$ from *one* point $q \in K$ at a time; compactness lets you fuse infinitely many pairwise bubbles into one buffer around $p$.:sidenote[Francis Su (Lecture 12) calls this the "compact car" trick: each $q \in K$ gets an open neighborhood $W_q$ paired with a partner $V_q$ around $p$, and compactness trims the partners down to a finite minimum radius.]

---

:::remark[On the Scratchpad: Why Radius d(p,q)/2? Would d(p,q)/3 Work or d(p,q) Fail?]{foldable}
Suppose $p \notin K$ and $q \in K$, with $r = d(p, q) > 0$. Why does Rudin choose radii smaller than $\frac{1}{2}d(p, q)$ (and why does Francis Su use $r/2$ directly)?

* **Why $r = d(p, q)/2$ works (and $< \frac{1}{2}d(p, q)$ gives extra margin):** Because open balls use strict inequality $<$, setting $V_q = N_{d(p,q)/2}(p)$ and $W_q = N_{d(p,q)/2}(q)$ already makes them disjoint: any $x \in V_q \cap W_q$ would force $d(p, q) \le d(p, x) + d(x, q) < \frac{1}{2}d(p,q) + \frac{1}{2}d(p,q) = d(p, q)$, a contradiction. Rudin picks radius $< \frac{1}{2}d(p, q)$ simply for safety.
* **Would $r = d(p, q)/3$ work?** **Yes!** Any factor $\alpha \le \frac{1}{2}$ works, because $d(p, x) + d(x, q) < \alpha d(p,q) + \alpha d(p,q) \le d(p,q)$ still contradicts the triangle inequality.
* **Would $r = d(p, q)$ fail?** **Yes!** In $\mathbb{R}$, take $p = 0$ and $q = 2$ ($d(0, 2) = 2$). Balls of radius $d(p, q) = 2$ give $N_2(0) = (-2, 2)$ and $N_2(2) = (0, 4)$, which overlap along $(0, 2)$—destroying disjointness! Even radius $\frac{2}{3}d(p, q)$ fails.:sidenote[Bergman M104 Q&A (bqa-41) also explains why we intersect finitely many $V_{q_i}$ instead of all $V_q$: an infinite intersection of open sets can collapse to a non-open singleton.]
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.34)

:::::proof[Verbatim Proof of Rudin Theorem 2.34]

::::step[[Pairwise Separate] Step 1: Separate an Exterior Point from Each Point of K]{uses="H1" cites="neighborhoods-limit-points-and-open-closed-sets"}
Let $K$ be a compact subset of a metric space $X$ ($H1$). We prove that the complement $K^c$ is open in $X$.

Suppose $p \in X$ and $p \notin K$. For each $q \in K$, we have $p \neq q$, so $d(p, q) > 0$. Let $V_q$ and $W_q$ be neighborhoods of $p$ and $q$, respectively, of radius less than $\frac{1}{2} d(p, q)$ (Definition 2.18(a), [[neighborhoods-limit-points-and-open-closed-sets]]).

:::warrant[Why are the neighborhoods around p and q disjoint?]
Suppose $x \in V_q \cap W_q$. Then $d(p, x) < \frac{1}{2}d(p, q)$ and $d(x, q) < \frac{1}{2}d(p, q)$. By the triangle inequality ([[metric-spaces-and-standard-examples]]),
$$
d(p, q) \le d(p, x) + d(x, q) < \frac{1}{2}d(p, q) + \frac{1}{2}d(p, q) = d(p, q),
$$
a contradiction. Thus $V_q \cap W_q = \emptyset$ for every $q \in K$.
:::
::::

::::step[[Extract Subcover] Step 2: Extract a Finite Subcover of K]{uses="H1,H2" cites="neighborhoods-open-and-infinite-limit-points"}
By Theorem 2.19 ([[neighborhoods-open-and-infinite-limit-points]]), each neighborhood $W_q$ is open in $X$. Since $q \in W_q$ for every $q \in K$, the family $\{W_q \mid q \in K\}$ is an open cover of $K$.

Because $K$ is compact ($H2$), there exist finitely many points $q_1, \dots, q_n \in K$ such that
$$
K \subseteq W_{q_1} \cup \dots \cup W_{q_n} = W.
$$
::::

::::step[[Finite Intersect] Step 3: Intersect the Corresponding Neighborhoods of p]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions"}
Define
$$
V = V_{q_1} \cap \dots \cap V_{q_n}.
$$
Because $V$ is a finite intersection of neighborhoods of $p$ (each open by Theorem 2.19), $V$ is an open neighborhood of $p$ of radius equal to the minimum of the finitely many radii of $V_{q_1}, \dots, V_{q_n}$. Moreover, $V$ does not intersect $W$.

:::warrant[Why does V miss W, and what if K is empty?]
If $x \in V \cap W$, then $x \in W_{q_i}$ for some $i \in \{1, \dots, n\}$ and simultaneously $x \in V \subseteq V_{q_i}$, contradicting $V_{q_i} \cap W_{q_i} = \emptyset$. In the degenerate case $K = \emptyset$, $K^c = X$ is already open without needing any $q_i$.
:::
::::

::::step[[Conclude] Step 4: Conclude the Complement Is Open and K Is Closed]{uses="H1,H2" cites="open-closed-duality-and-arbitrary-unions" proves="G"}
Since $K \subseteq W$ and $V \cap W = \emptyset$, it follows that $V \subseteq K^c$. Thus $p$ is an interior point of $K^c$.

Because $p \in K^c$ was arbitrary, $K^c$ is open in $X$. By Theorem 2.23 ([[open-closed-duality-and-arbitrary-unions]]), $K$ is closed in $X$, proving ($G$). $\blacksquare$
::::

::::step[[Distractor] Intersect All Neighborhoods Without Using Compactness]{distractor reason="An infinite intersection of open neighborhoods of p need not contain any open neighborhood of p; for example, the intersection of (-1/n, 1/n) is the singleton zero, which is not open."}
Skip Step 2 and set $V = \bigcap_{q \in K} V_q$ directly, claiming $V$ is a neighborhood of $p$ disjoint from $K$.
::::

:::::

---

## 2. Numeric Trace in $\mathbb{R}$: $K = [1, 3]$ and $p = 0$

Watch Steps 1–4 run with explicit numbers for $K = [1, 3] \subseteq \mathbb{R}$ and $p = 0 \notin K$, taking half-distance radius $r_q = \frac{1}{2}d(0, q) = q/2$:

1. **Sample pairs $(V_q, W_q)$ (Step 1):**
   * At $q_1 = 1$: $V_1 = (-1/2, 1/2)$ and $W_1 = (1/2, 3/2)$ are disjoint.
   * At $q_2 = 2$: $V_2 = (-1, 1)$ and $W_2 = (1, 3)$ are disjoint.
   * At $q_3 = 3$: $V_3 = (-3/2, 3/2)$ and $W_3 = (3/2, 9/2)$ are disjoint.
2. **Finite subcover (Step 2):** These three intervals already cover $K$: $[1, 3] \subseteq W_1 \cup W_2 \cup W_3 = (1/2, 9/2) = W$.
3. **Finite intersection (Steps 3–4):** Intersecting the partner balls gives $V = V_1 \cap V_2 \cap V_3 = (-1/2, 1/2)$, a ball around $0$ of positive radius $\min(1/2, 1, 3/2) = 1/2$ completely disjoint from $[1, 3]$.:sidenote[Now contrast non-compact $E = (1, 3]$ with $p = 1$: as $q \to 1^+$, the radii $d(1, q)/2 \to 0$, so intersecting all $V_q$ collapses to $\{1\}$ and reveals why Step 2 is mandatory!]

* **Nature of proof:** Non-constructive in general (compactness guarantees the finite subcover $W_{q_1}, \dots, W_{q_n}$ without computing it explicitly).

:::tip[30-Second Takeaway]
To prove $K^c$ is open, take any $p \notin K$, put disjoint balls $V_q, W_q$ of radius $< \frac{1}{2}d(p,q)$ around $p$ and each $q \in K$, use compactness of $K$ to trim $\{W_q\}$ to finitely many $W_{q_1}, \dots, W_{q_n}$, and intersect the matching $V_{q_i}$. Finiteness guarantees $\bigcap_{i=1}^n V_{q_i}$ keeps a positive minimum radius inside $K^c$.
:::
