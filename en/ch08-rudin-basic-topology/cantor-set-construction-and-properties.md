---
uid: MK-KSTXTA
kind: concept
subtype: structure
slug: cantor-set-construction-and-properties
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۴۴ — ساختار و خواص مجموعهٔ کانتور
title_en: 2.44 — Cantor Set Construction and Properties (2.44)
aliases: []
slogan_fa: ساخت مجموعهٔ کانتور با حذف پی‌درپی ثلث‌های میانی؛ مجموعه‌ای فشرده، کامل، ناشمارا و فاقد هرگونه بازهٔ باز
slogan_en: Middle-thirds construction yielding a compact, perfect, uncountable set containing no open segment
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
  - rudin-pma-3e#Sec2.44:p41-42
  - abbott-ua-2e#Sec3.1:p81-83
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:31Z'
updated: '2026-12-03T23:03:31Z'
rel_requires:
  - theorem-uncountability-of-perfect-sets
  - cantor-intersection-theorem-compact
tags:
  - cantor-set
  - perfect-sets
  - compact-sets
  - uncountability
  - ternary-expansion
  - rudin
  - stage1-english
---

:::abstract[Motivation and Intuition]
Every closed interval $[a, b]$ ($a < b$) is a perfect set, so one might guess that every perfect subset of $\mathbb{R}^1$ must contain at least one open segment. Rudin 2.44 refutes this intuition with the **Cantor set** $P \subseteq [0, 1]$: a compact, perfect, uncountable fractal dust that contains no open segment at all.
:::

---

## 1. Formal Construction (Rudin 2.44, pp. 41–42)

:::definition[The Cantor Middle-Thirds Set]{#definition}
Let $E_0 = [0, 1]$. Remove the open middle-third segment $(1/3, 2/3)$ to obtain

$$
E_1 = \left[0, \frac{1}{3}\right] \cup \left[\frac{2}{3}, 1\right].
$$

Remove the open middle thirds of both intervals in $E_1$ to obtain

$$
\begin{aligned}
E_2 &= \left[0, \frac{1}{9}\right] \cup \left[\frac{2}{9}, \frac{3}{9}\right] \\
    &\quad \cup \left[\frac{6}{9}, \frac{7}{9}\right] \cup \left[\frac{8}{9}, 1\right].
\end{aligned}
$$

Continuing inductively by removing the open middle third of each closed interval in $E_{n-1}$, we obtain a sequence of compact sets $E_n$ satisfying:

1. $E_1 \supseteq E_2 \supseteq E_3 \supseteq \cdots$, and
2. $E_n$ is the union of $2^n$ disjoint closed intervals, each of length $3^{-n}$.

The :cloze[Cantor set]{hint="compact perfect set with no segments"} is the nested intersection

$$
P = \bigcap_{n=1}^\infty E_n.
$$
:::

Explore stages $E_0$ through $E_4$ interactively in [[cantor-set-ternary-visual-lab]].

---

## 2. Core Topological Properties (Rudin 2.44)

Rudin establishes four fundamental properties directly from the $E_n$ construction:

### Compact and Nonempty

Each $E_n$ is a finite union of closed intervals in $[0, 1]$, hence closed and bounded, so compact by [[theorem-heine-borel]]. Thus $P = \bigcap_{n=1}^\infty E_n$ is a closed subset of the compact set $E_1$, hence compact ([[closed-subsets-of-compact-sets]]), and nonempty by [[cantor-intersection-theorem-compact]] (Corollary to Theorem 2.36).

### Contains No Segment

No open segment of the form

$$
\left(\frac{3k + 1}{3^m}, \frac{3k + 2}{3^m}\right)
$$

with $m \in \mathbb{N}$ and integer $k \ge 0$ (noting Bergman's correction to Rudin p. 42 that $k = 0$ is included) intersects $P$. Because every segment $(\alpha, \beta)$ contains such a segment once $3^{-m} < (\beta - \alpha)/6$, $P$ contains no segment. (More simply, as Bergman notes, $E_n$ contains no segment of length strictly greater than $3^{-n}$.)

### Perfect

Since $P$ is closed, it suffices to show $P$ has no isolated points. Let $x \in P$ and let $S$ be any open segment containing $x$. Let $I_n$ be the closed interval of $E_n$ containing $x$, and choose $n$ large enough that $I_n \subseteq S$ (possible because the length of $I_n$ is $3^{-n}$).

Let $x_n$ be an endpoint of $I_n$ with $x_n \neq x$. Because endpoints of $E_n$ are never removed at subsequent stages, $x_n \in P \cap S$. Hence $x$ is a limit point of $P$, and $P$ is perfect.

### Uncountable

Since $P$ is a nonempty perfect subset of $\mathbb{R}^1$, [[theorem-uncountability-of-perfect-sets]] (Rudin Theorem 2.43) immediately implies that $P$ is uncountable. Rudin concludes Section 2.44 by noting that $P$ furnishes a canonical example of an uncountable set of measure zero.

---

## 3. Supplementary Remark: Ternary Expansion and Total Length (Abbott 3.1)

:::remark[Supplementary Perspective from Abbott Section 3.1]{foldable}
* **Total removed length:** At stage $n$, we remove $2^{n-1}$ disjoint open intervals, each of length $3^{-n}$. The total length removed across all stages is the geometric series

$$
\sum_{n=1}^\infty \frac{2^{n-1}}{3^n} = \frac{1/3}{1 - 2/3} = 1,
$$

while the total length of the remaining $2^n$ closed intervals in $E_n$ is $(2/3)^n \to 0$.

* **Base-3 (ternary) characterization:** A point $x \in [0, 1]$ belongs to $P$ if and only if $x$ admits a base-3 expansion $x = \sum_{n=1}^\infty a_n / 3^n$ using only digits $a_n \in \{0, 2\}$ (omitting the middle-third digit $1$). Endpoints have dual ternary expansions—for instance, $1/3 = (0.1)_3 = (0.0222\ldots)_3 \in P$—and $P$ also contains uncountably many non-endpoint elements, such as $1/4 = (0.020202\ldots)_3 \in P$.
:::

---

## 4. Quick Litmus Test and Comparison

| Property | Closed Interval $[0, 1]$ | Rational Numbers $\mathbb{Q} \cap [0, 1]$ | Cantor Set $P$ |
| :--- | :--- | :--- | :--- |
| Compact | Yes | No | Yes |
| Perfect | Yes | No (not closed) | Yes |
| Uncountable | Yes | No | Yes |
| Contains an open segment | Yes | No | No |
| Remaining length at stage $n$ | $1$ | N/A | $(2/3)^n \to 0$ |

:::question[Learner-Generated Example Challenge]
Verify directly from the middle-thirds construction why $1/4$ is never removed at any stage $E_n$ (hint: check which third of $[0, 1]$, $[0, 1/3]$, and $[2/9, 1/3]$ contains $1/4$).
:::

:::tip[Exercises Solvable Up to This Point]
Now that Heine–Borel, perfect sets, and the Cantor set (`Sec 2.38–2.44`) are in place, tackle Exercises 17–18 on perfect/Cantor-like sets and Exercises 27–28 on condensation points and Cantor–Bendixson: [[rudin-ch2-ex-17]], [[rudin-ch2-ex-18]], [[rudin-ch2-ex-27]], and [[rudin-ch2-ex-28]].
:::
