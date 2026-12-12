---
uid: MK-HN0YBS
kind: assertion
subtype: theorem
slug: nested-intervals-and-k-cells
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۳۸–۲.۳۹ — بازه‌های تودرتو و k-سلول‌های تودرتو
title_en: 2.38–2.39 — Nested Intervals and Nested k-Cells (Theorems 2.38-2.39)
aliases:
  - Rudin Theorem 2.38
  - Rudin Theorem 2.39
  - Nested Intervals Theorem
slogan_fa: اشتراک هر دنبالهٔ نزولی از بازه‌های بستهٔ ناتهی یا k-سلول‌های بسته در فضای اقلیدسی ناتهی است
slogan_en: The intersection of any nested sequence of nonempty closed intervals or k-cells in R^k is nonempty
msc_primary: '54D30'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - rudin-pma-3e#Sec2.38-2.39:p38-39
  - bergman-rudin-notes#p31
  - mattuck-analysis#Ch6:p78-93
  - su-real-analysis-lectures#Lec13
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-06T11:00:00Z'
rel_requires:
  - closure-of-a-set-and-supremum-membership
  - real-field-existence-theorem
  - metric-spaces-and-standard-examples
tags:
  - nested-intervals
  - k-cells
  - completeness
  - compactness
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
How do we guarantee that repeatedly halving a closed box never vanishes into empty air? Before proving that $k$-cells are compact, we need a direct completeness witness inside $\mathbb{R}$. Rudin Theorems 2.38 and 2.39 derive this nonempty-intersection property from the least-upper-bound axiom ([[real-field-existence-theorem]]), powering the bisection argument in [[theorem-k-cells-are-compact]].
:::

**In plain terms:** Imagine Russian nesting dolls of closed intervals $I_1 \supseteq I_2 \supseteq I_3 \supseteq \cdots$, each closed and bounded inside the previous one. No matter how small the dolls shrink, at least one real number survives inside every single doll.:sidenote[Mattuck (§6.1, Theorem 6.1, pp. 78–80) treats the Nested Interval Theorem as the concrete geometric expression of completeness: shrinking intervals cannot slip through a hole in the real line.]

---

## 1. Nested Intervals in One Dimension (Rudin Theorem 2.38)

:::theorem[Nested Intervals Theorem in R]{#statement}
If :hyp[$\{I_n\}$ is a sequence of closed intervals $I_n = [a_n, b_n]$ in $\mathbb{R}^1$]{#H1} such that :hyp[$I_n \supseteq I_{n+1}$ for $n = 1, 2, 3, \dots$]{#H2}, then :goal[$\bigcap_{n=1}^{\infty} I_n$ is not empty]{#G} (Rudin Theorem 2.38, p. 38).
:::

:::remark[Bergman Clarification on Degenerate Intervals]{foldable}
In his *Errata and Addenda* (p. 31), Bergman notes that the definition of a closed interval $[a, b]$ in Rudin Definition 2.17 should assume $a \le b$ (permitting single-point intervals $[a, a]$), whereas a segment $(a, b)$ requires $a < b$. Allowing $a \le b$ matches the chain $a_n \le a_{m+n} \le b_{m+n} \le b_m$ used below.
:::

:::::proof[Verbatim Proof of Rudin Theorem 2.38]{foldable}

::::step[[Setup] Step 1: Collect the Left Endpoints and Bound Them Above]{uses="H1,H2"}
Write $I_n = [a_n, b_n]$ ($H1$) and let $E$ be the set of all left endpoints $a_n$ ($n = 1, 2, 3, \dots$). Since $I_1 \supseteq I_2 \supseteq \cdots$ ($H2$), every $a_n$ lies in $I_1 = [a_1, b_1]$. Thus $E$ is nonempty and bounded above by $b_1$.
::::

::::step[[Key Choice] Step 2: Take the Supremum and Compare Endpoints]{uses="H1,H2" cites="real-field-existence-theorem"}
By the least-upper-bound property of $\mathbb{R}$ ([[real-field-existence-theorem]]), set $x = \sup E$. If $m$ and $n$ are positive integers, the nesting condition ($H2$) yields $I_{m+n} \subseteq I_n$ and $I_{m+n} \subseteq I_m$. Hence

$$
a_n \le a_{m+n} \le b_{m+n} \le b_m.
$$
::::

::::step[[Close Proof] Step 3: Verify Membership in Every Interval]{uses="H1,H2" proves="G"}
Fixing $m$, the inequality $a_n \le b_m$ holds for all $n$, so $b_m$ is an upper bound of $E$. Therefore $x = \sup E \le b_m$ for each $m$. Because $a_m \in E$ immediately gives $a_m \le x$, we obtain $x \in I_m$ for every $m = 1, 2, 3, \dots$, proving ($G$). $\blacksquare$
::::

:::::

---

## 2. Nested $k$-Cells and Bisection Visualization (Rudin Theorem 2.39)

Recall from [[metric-spaces-and-standard-examples]] (Rudin Definition 2.17) that a $k$-cell in $\mathbb{R}^k$ is the Cartesian product of $k$ closed intervals $[a_j, b_j]$.

:::theorem[Nested k-Cells Theorem in Euclidean Space]{#thm-nested-k-cells}
Let $k$ be a positive integer. If $\{I_n\}$ is a sequence of $k$-cells such that $I_n \supseteq I_{n+1}$ ($n = 1, 2, 3, \dots$), then $\bigcap_{n=1}^{\infty} I_n$ is not empty (Rudin Theorem 2.39, p. 39).
:::

:::proof[Verbatim Proof of Rudin Theorem 2.39]{foldable}
Let $I_n$ consist of all points $\mathbf{x} = (x_1, \dots, x_k)$ such that

$$
a_{n,j} \le x_j \le b_{n,j} \qquad (1 \le j \le k;\ n = 1, 2, 3, \dots),
$$

and put $I_{n,j} = [a_{n,j}, b_{n,j}]$. For each coordinate $j$, the sequence $\{I_{n,j}\}$ satisfies Theorem 2.38, giving real numbers $x_j^*$ ($1 \le j \le k$) such that

$$
a_{n,j} \le x_j^* \le b_{n,j} \qquad (1 \le j \le k;\ n = 1, 2, 3, \dots).
$$

Setting $\mathbf{x}^* = (x_1^*, \dots, x_k^*)$, we conclude that $\mathbf{x}^* \in I_n$ for all $n \ge 1$. $\blacksquare$
:::

### Concrete Bisection Visualization Hook

In bisection proofs, each stage splits $[a_n, b_n]$ at its midpoint and keeps one closed half.:sidenote[Unlike Mattuck's narrower version that assumes lengths shrink to zero to get uniqueness, Rudin Theorem 2.38 drops that hypothesis: the intersection can be an entire interval rather than a single point.] For instance, starting from $I_0 = [0, 1]$ and keeping alternating halves produces

$$
\begin{aligned}
[0, 1] &\supseteq \left[0, \frac{1}{2}\right] \supseteq \left[\frac{1}{4}, \frac{1}{2}\right] \\
&\supseteq \left[\frac{1}{4}, \frac{3}{8}\right] \supseteq \left[\frac{5}{16}, \frac{3}{8}\right] \supseteq \cdots,
\end{aligned}
$$

which squeezes down to the unique point $x^* = \frac{1}{3}$. You can watch this shrinking dyadic box directly in [[open-cover-and-bisection-visual-lab]].:sidenote[If instead we take $I_n = \lbrack 0, 1 + 1/n \rbrack$, the nested intersection is the entire closed interval from $0$ to $1$, showing that Theorem 2.38 guarantees existence rather than uniqueness.]

---

## 3. Hypothesis Stress Test, Converse Check, and Circularity Guard

| Condition Changed | Effect on $\bigcap_{n=1}^{\infty} I_n$ | Concrete Witness |
| :--- | :--- | :--- |
| Drop closedness | Nested nonempty sets can intersect to $\emptyset$ | $J_n = (0, 1/n) \implies \bigcap_{n=1}^{\infty} J_n = \emptyset$ |
| Drop boundedness | Closed nested rays can drift to $+\infty$ | $F_n = [n, \infty) \implies \bigcap_{n=1}^{\infty} F_n = \emptyset$ |
| Switch $\mathbb{R}$ to $\mathbb{Q}$ | Completeness fails; rational intervals miss irrational target | $I_n = \{q \in \mathbb{Q} : \sqrt{2} - \frac{1}{n} \le q \le \sqrt{2} + \frac{1}{n}\} \implies \bigcap I_n = \emptyset$ |

**Is the converse true?** If a nested sequence $I_1 \supseteq I_2 \supseteq \cdots$ has $\bigcap_{n=1}^\infty I_n \neq \emptyset$, must each $I_n$ be closed and bounded? **No**—for example, $(-1/n, 1/n)$ and $[-n, \infty)$ are nested and both contain $0$. Closedness and boundedness are *sufficient*, not necessary, for a nonempty intersection.

Once [[theorem-k-cells-are-compact]] proves every $k$-cell is compact, Theorem 2.39 becomes a special case of [[cantor-intersection-theorem-compact]]. Proving Theorems 2.38 and 2.39 first avoids circularity.:sidenote[The logical order is strict: LUB property of R implies Theorem 2.38, which gives Theorem 2.39, which then powers the bisection proof of k-cell compactness.]

:::tip[30-Second Takeaway]
Every nested sequence of nonempty closed intervals in $\mathbb{R}$ traps at least one point $x = \sup \{a_n\}$ between all left and right endpoints. Applying this coordinatewise proves Rudin Theorem 2.39 for $k$-cells, giving the non-circular completeness engine behind [[open-cover-and-bisection-visual-lab]] and [[theorem-k-cells-are-compact]].
:::
