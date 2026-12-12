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
  - silvia-companion-1999#Sec3.3.4:p106-109
  - su-real-analysis-lectures#Lec13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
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
* **Three-line roadmap:** Assume an open cover $\{G_\alpha\}$ of $I$ lacks a finite subcover $\leftarrow$ bisect into nested uncoverable subcells $I_n$ of diameter $\le 2^{-n}\delta$ $\leftarrow$ trap $\mathbf{x}^* \in \bigcap I_n$ in one $G_\alpha$, forcing $I_n \subseteq G_\alpha$.
* **Motivation:** If a box resists finite covering, at least one of its $2^k$ halves also resists; repeating this shrinks an uncoverable box inside one neighborhood.
:::

**In plain terms:** Play a "lion-hunting" game on a closed box $I$. If $I$ has no finite subcover, chop it into $2^k$ sub-boxes and chase an uncoverable piece forever until one open set swallows it whole.:sidenote[Because a single open neighborhood has positive radius r, any box centered near the shared point with diameter smaller than r fits completely inside that one open set.]

---

:::remark[Scratchwork: Why Diameter Scaling 2^{-n}\delta < r Closes the Trap]{foldable}
How do we discover the quantitative bound $|\mathbf{x} - \mathbf{y}| \le 2^{-n}\delta$ before writing the formal proof?

1. **Measure the whole box first:** On $I = \prod_{j=1}^k [a_j, b_j]$, any two points differ by at most $b_j - a_j$ in coordinate $j$, giving Euclidean diagonal $\delta = \bigl(\sum_{j=1}^k (b_j - a_j)^2\bigr)^{1/2}$.
2. **Track one halving step:** Bisecting every coordinate interval multiplies each edge length by $1/2$. Factoring $1/2$ out of the square root scales the diagonal from $\delta$ to $2^{-1}\delta$, and after $n$ rounds to $2^{-n}\delta$.
3. **Match the radius $r$:** Once $\mathbf{x}^* \in \bigcap_{n=1}^\infty I_n$ lands in an open set $G_\alpha$ with ball $N_r(\mathbf{x}^*) \subseteq G_\alpha$, the radius $r > 0$ is fixed. Choosing $n$ large enough that $2^{-n}\delta < r$ forces every $\mathbf{y} \in I_n$ into $N_r(\mathbf{x}^*)$, contradicting that $I_n$ needed infinitely many sets.
:::

---

## 1. Interactive Formal Proof (Rudin Theorem 2.40, pp. 39–40)

:::::proof[Bisection Proof That Every k-Cell Is Compact]

::::step[[Setup] Step 1: Bound Distances Inside the k-Cell]{uses="H1" cites="euclidean-space-inner-product-and-norm"}
Let $I$ be the $k$-cell ($H1$) consisting of all points $\mathbf{x} = (x_1, \dots, x_k)$ with $a_j \le x_j \le b_j$ ($1 \le j \le k$). Put

$$
\delta = \left\{ \sum_{j=1}^{k} (b_j - a_j)^2 \right\}^{1/2}.
$$

By the Euclidean norm ([[euclidean-space-inner-product-and-norm]]), every pair $\mathbf{x}, \mathbf{y} \in I$ satisfies $|\mathbf{x} - \mathbf{y}| \le \delta$.
::::

::::step[[Contradiction Trap] Step 2: Assume No Finite Subcover and Bisect Once]{uses="H1" cites="open-covers-and-compact-sets"}
Suppose, for contradiction, that some open cover $\{G_\alpha\}$ of $I$ ([[open-covers-and-compact-sets]]) admits no finite subcover of $I$.

Set $c_j = (a_j + b_j)/2$ for $1 \le j \le k$. The intervals $[a_j, c_j]$ and $[c_j, b_j]$ form $2^k$ $k$-cells $Q_i$ whose union is $I$. At least one $Q_i$, call it $I_1$, cannot be covered by any finite subcollection of $\{G_\alpha\}$ (otherwise uniting the $2^k$ finite subcollections would cover $I$).:sidenote[Notice the pigeonhole logic: a finite union of finite sets is finite, so if every subcell had a finite subcover, the whole box I would too.]
::::

::::step[[Induction] Step 3: Construct a Nested Sequence of Uncoverable Subcells]{uses="H1"}
Subdivide $I_1$ by the same rule and continue inductively. We obtain a sequence $\{I_n\}$ of $k$-cells satisfying three properties:

1. $I \supseteq I_1 \supseteq I_2 \supseteq I_3 \supseteq \cdots$;
2. no $I_n$ is covered by any finite subcollection of $\{G_\alpha\}$;
3. if $\mathbf{x} \in I_n$ and $\mathbf{y} \in I_n$, then $|\mathbf{x} - \mathbf{y}| \le 2^{-n}\delta$.

:::warrant[Why does each subdivision halve the diameter bound?]
At each stage, every coordinate interval $[a_j, b_j]$ is replaced by a half-interval of length $(b_j - a_j)/2$. After $n$ stages each edge has length $2^{-n}(b_j - a_j)$, so the diagonal is $\bigl\{\sum_{j=1}^{k} (2^{-n}(b_j - a_j))^2\bigr\}^{1/2} = 2^{-n}\delta$.
:::
::::

::::step[[Key Choice] Step 4: Locate a Common Point and an Open Neighborhood]{uses="H1" cites="nested-intervals-and-k-cells"}
By property (1) and [[nested-intervals-and-k-cells]] (Rudin Theorem 2.39), there is a point $\mathbf{x}^*$ lying in every $I_n$.

Since $\{G_\alpha\}$ covers $I$, some index $\alpha$ satisfies $\mathbf{x}^* \in G_\alpha$. Because $G_\alpha$ is open, there exists $r > 0$ such that $|\mathbf{y} - \mathbf{x}^*| < r$ implies $\mathbf{y} \in G_\alpha$.
::::

::::step[[Close Contradiction] Step 5: Trap a Small Subcell Inside One Open Set]{uses="H1" cites="archimedean-property-and-density-of-q" proves="G"}
Choose $n$ large enough that $2^{-n}\delta < r$. Such an $n$ exists, because $2^n \le \delta/r$ for all $n \ge 1$ would contradict the archimedean property of $\mathbb{R}$ ([[archimedean-property-and-density-of-q]], using $n < 2^n$).

For this $n$, property (3) shows every $\mathbf{y} \in I_n$ satisfies $|\mathbf{y} - \mathbf{x}^*| \le 2^{-n}\delta < r$, so $\mathbf{y} \in G_\alpha$. Thus $I_n \subseteq G_\alpha$, contradicting property (2) since a single set covers $I_n$. This proves ($G$). $\blacksquare$

:::warrant[How Common Point + Shrinking Diameter Trap I_n Inside One Open Set]
Because $\mathbf{x}^* \in \bigcap_{m=1}^\infty I_m$, we have $\mathbf{x}^* \in I_n$ in particular. Combining $\mathbf{x}^* \in I_n$ with $\operatorname{diam}(I_n) \le 2^{-n}\delta < r$ forces every $\mathbf{y} \in I_n$ into $N_r(\mathbf{x}^*) \subseteq G_\alpha$.
:::
::::

::::step[Distractor: Claim Every Subcell Lacks a Finite Subcover]{distractor reason="Only at least one of the 2^k subcells must fail to have a finite subcover; the remaining subcells might already be covered by finitely many sets."}
Because $I$ has no finite subcover, every one of its $2^k$ subcells $Q_i$ must also fail to have a finite subcover, so we may pick $I_1 = Q_1$ arbitrarily.
::::

:::::

---

* **Nature of proof:** Non-constructive proof by contradiction (uses the nested $k$-cell theorem and selects an uncoverable subcell at each stage without computing a finite subcover).:sidenote[The proof never builds an explicit algorithm for picking the finite subcover; it uses countable choice at each halving step to follow a bad branch.]

---

## 2. Concrete Numerical Bisection Trace on $[0, 1]$

Let us trace this exact halving mechanism on $I = [0, 1]$ ($k = 1$, $\delta = 1$). Suppose an uncoverable branch converges to $x^* = 1/3$, and the covering set $G_\alpha$ containing $1/3$ holds the open neighborhood $(1/3 - 0.1, 1/3 + 0.1)$ (so $r = 0.1$):

| Stage $n$ | Left vs Right Halves | Chosen Uncoverable Cell $I_n$ | Diameter Bound $2^{-n}\delta$ | Trapped Inside $G_\alpha$? |
| :--- | :--- | :--- | :--- | :--- |
| $0$ | Start: $[0, 1]$ | $[0, 1]$ | $1.0000$ | No ($1.0 > 0.1$) |
| $1$ | $[0, 1/2]$ vs $[1/2, 1]$ | $[0, 1/2]$ | $0.5000$ | No ($0.5 > 0.1$) |
| $2$ | $[0, 1/4]$ vs $[1/4, 1/2]$ | $[1/4, 1/2]$ | $0.2500$ | No ($0.25 > 0.1$) |
| $3$ | $[1/4, 3/8]$ vs $[3/8, 1/2]$ | $[1/4, 3/8]$ | $0.1250$ | No ($0.125 > 0.1$) |
| $4$ | $[1/4, 5/16]$ vs $[5/16, 3/8]$ | $[5/16, 3/8]$ | $0.0625$ | **Yes** ($0.0625 < 0.1$) |

By stage $n = 4$, $I_4 = [0.3125, 0.375]$ lies strictly inside $(0.233\dots, 0.433\dots) \subseteq G_\alpha$. Explore this exact sequence interactively in [[open-cover-and-bisection-visual-lab]].

---

## 3. Visualizing Bisection in Dimensions $k = 1, 2, 3$ (Silvia Sec. 3.3.4)

Setting $c_j = (a_j + b_j)/2$ for each coordinate $1 \le j \le k$ produces two half-intervals $[a_j, c_j]$ and $[c_j, b_j]$ per axis, yielding $2^k$ congruent subcells whose union is $I$:

* **$k = 1$ (Segment $\to 2$ halves):** $I = [a_1, b_1]$ splits at $c_1 = (a_1 + b_1)/2$ into $2^1 = 2$ intervals $[a_1, c_1]$ and $[c_1, b_1]$, halving the length from $\delta = b_1 - a_1$ to $\delta/2$.
* **$k = 2$ (Rectangle $\to 4$ quadrants):** $I = [a_1, b_1] \times [a_2, b_2]$ splits along $x_1 = c_1$ and $x_2 = c_2$ into $2^2 = 4$ quadrants:
$$
[a_1, c_1] \times [a_2, c_2],\quad
[a_1, c_1] \times [c_2, b_2],\quad
[c_1, b_1] \times [a_2, c_2],\quad
[c_1, b_1] \times [c_2, b_2].
$$
* **$k = 3$ (Box $\to 8$ octants):** $I = \prod_{j=1}^3 [a_j, b_j]$ splits across the three midpoint planes $x_j = c_j$ into $2^3 = 8$ congruent sub-boxes $\prod_{j=1}^3 J_j$, where each $J_j \in \{[a_j, c_j], [c_j, b_j]\}$.:sidenote[In dimension k, the branching factor 2^k grows exponentially, yet remains finite at every stage so the pigeonhole step works in any finite dimension.]

:::tip[30-Second Takeaway]
If a closed $k$-cell lacked a finite subcover, bisecting all $k$ coordinates would always leave at least one uncoverable subcell of diameter $2^{-n}\delta$. By Theorem 2.39 those nested subcells share a point $\mathbf{x}^* \in G_\alpha$. Once $2^{-n}\delta$ drops below the neighborhood radius $r$ of $\mathbf{x}^*$, the single open set $G_\alpha$ swallows $I_n$ whole.
:::
