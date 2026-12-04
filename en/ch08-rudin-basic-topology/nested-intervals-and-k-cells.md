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
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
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
Before proving that closed intervals or $k$-cells are compact, we need a direct completeness guarantee that shrinking closed boxes cannot vanish into empty air. Rudin Theorems 2.38 and 2.39 derive this nonempty intersection property straight from the least-upper-bound property of $\mathbb{R}$ ([[real-field-existence-theorem]]), supplying the engine for the bisection proof of [[theorem-k-cells-are-compact]].
:::

---

## 1. Nested Intervals in One Dimension (Rudin Theorem 2.38)

:::theorem[Nested Intervals Theorem in R]{#statement}
If :hyp[$\{I_n\}$ is a sequence of closed intervals $I_n = [a_n, b_n]$ in $\mathbb{R}^1$]{#H1} such that :hyp[$I_n \supseteq I_{n+1}$ for $n = 1, 2, 3, \dots$]{#H2}, then :goal[$\bigcap_{n=1}^{\infty} I_n$ is not empty]{#G} (Rudin Theorem 2.38, p. 38).
:::

:::remark[Bergman Clarification on Degenerate Intervals]{foldable}
In his *Errata and Addenda* (p. 31), Bergman notes that the definition of a closed interval $[a, b]$ in Rudin Definition 2.17 should include the hypothesis $a \le b$ (permitting single-point intervals $[a, a]$), whereas a segment $(a, b)$ requires $a < b$. Allowing $a \le b$ matches the inequality $a_n \le a_{m+n} \le b_{m+n} \le b_m$ used in the proof below.
:::

:::::proof[Verbatim Proof of Rudin Theorem 2.38]{foldable}

::::step[Step 1: Collect the Left Endpoints and Bound Them Above]{uses="H1,H2"}
Write $I_n = [a_n, b_n]$ ($H1$) and let $E$ be the set of all left endpoints $a_n$ ($n = 1, 2, 3, \dots$). Since $I_1 \supseteq I_2 \supseteq \cdots$ ($H2$), every $a_n$ belongs to $I_1 = [a_1, b_1]$, so $E$ is nonempty and bounded above by $b_1$.
::::

::::step[Step 2: Take the Supremum and Compare Endpoints]{uses="H1,H2" cites="real-field-existence-theorem"}
By the least-upper-bound property of $\mathbb{R}$ ([[real-field-existence-theorem]]), let $x = \sup E$. If $m$ and $n$ are any positive integers, then the nesting condition ($H2$) yields $I_{m+n} \subseteq I_n$ and $I_{m+n} \subseteq I_m$, so

$$
a_n \le a_{m+n} \le b_{m+n} \le b_m.
$$
::::

::::step[Step 3: Verify Membership in Every Interval]{uses="H1,H2" proves="G"}
Fixing $m$, the inequality $a_n \le b_m$ holds for all $n$, so $b_m$ is an upper bound of $E$. Hence $x = \sup E \le b_m$ for each $m$. Since it is obvious that $a_m \le x$ (because $a_m \in E$), we see that $x \in I_m$ for $m = 1, 2, 3, \dots$, proving ($G$). $\blacksquare$
::::

:::::

---

## 2. Nested k-Cells in Euclidean Space (Rudin Theorem 2.39)

Recall from [[metric-spaces-and-standard-examples]] (Rudin Definition 2.17) that a $k$-cell in $\mathbb{R}^k$ is the Cartesian product of $k$ closed intervals $[a_j, b_j]$.

:::theorem[Nested k-Cells Theorem in Euclidean Space]{#thm-nested-k-cells}
Let $k$ be a positive integer. If $\{I_n\}$ is a sequence of $k$-cells such that $I_n \supseteq I_{n+1}$ ($n = 1, 2, 3, \dots$), then $\bigcap_{n=1}^{\infty} I_n$ is not empty (Rudin Theorem 2.39, p. 39).
:::

:::proof[Verbatim Proof of Rudin Theorem 2.39]{foldable}
Let $I_n$ consist of all points $\mathbf{x} = (x_1, \dots, x_k)$ such that

$$
a_{n,j} \le x_j \le b_{n,j} \qquad (1 \le j \le k;\ n = 1, 2, 3, \dots),
$$

and put $I_{n,j} = [a_{n,j}, b_{n,j}]$. For each $j$, the sequence $\{I_{n,j}\}$ satisfies the hypotheses of Theorem 2.38. Hence there are real numbers $x_j^*$ ($1 \le j \le k$) such that

$$
a_{n,j} \le x_j^* \le b_{n,j} \qquad (1 \le j \le k;\ n = 1, 2, 3, \dots).
$$

Setting $\mathbf{x}^* = (x_1^*, \dots, x_k^*)$, we see that $\mathbf{x}^* \in I_n$ for $n = 1, 2, 3, \dots$. The theorem follows. $\blacksquare$
:::

---

## 3. Why Closedness and Boundedness Are Essential

* **Failure without closedness:** The open segments $J_n = (0, 1/n)$ satisfy $J_n \supseteq J_{n+1}$ and $J_n \neq \emptyset$, yet $\bigcap_{n=1}^{\infty} (0, 1/n) = \emptyset$.
* **Failure without boundedness:** The closed rays $F_n = [n, \infty)$ satisfy $F_n \supseteq F_{n+1}$ and are closed and nonempty, yet $\bigcap_{n=1}^{\infty} [n, \infty) = \emptyset$.
* **Connection to general compactness:** Once [[theorem-k-cells-are-compact]] establishes that every $k$-cell is compact, Theorem 2.39 becomes a special case of [[cantor-intersection-theorem-compact]] (Rudin Theorem 2.36 Corollary). Here, however, we prove Theorems 2.38 and 2.39 *first* to avoid circularity.
