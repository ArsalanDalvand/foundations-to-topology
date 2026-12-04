---
uid: MK-SAMXAY
kind: example
subtype: canonical
slug: rudin-ch2-examples-2-21-and-2-5
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۵ و ۲.۲۱ — مثال‌های کلاسیک شمارایی و رده‌بندی توپولوژیکی در کتاب رودین
title_en: 2.5 & 2.21 — Rudin's Canonical Examples of Countable Sets and Topological Classification
aliases:
  - Rudin Example 2.21
  - Rudin Example 2.5
slogan_fa: فهرست دقیق هشت نمونهٔ کلیدی ۲.۲۱(a)–(h) و تناظر ۲.۵ برای تثبیت تفاوت نقاط حدی، درونی، باز، بسته و کامل
slogan_en: Explicit verification of Rudin's canonical enumeration Example 2.5 and the 8 topological benchmarks 2.21(a)-(h)
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.5:p25
  - rudin-pma-3e#Sec2.21:p33
authors:
  - human:arsalan-dalvand
created: '2026-12-04T16:30:00Z'
updated: '2026-12-04T16:30:00Z'
rel_requires:
  - rudin-countability-bridge
  - neighborhoods-limit-points-and-open-closed-sets
tags:
  - rudin-ch2
  - canonical-examples
  - open-sets
  - limit-points
---

:::abstract[Why Examples 2.5 and 2.21 Matter]
Students reading Rudin Chapter 2 without inspecting Example 2.5 and Example 2.21(a)–(h) often memorize abstract definitions without concrete test cases. Together, these textbook benchmarks settle how countable sets are ordered cleanly and how open, closed, neither-open-nor-closed, both-open-and-closed, boundedness, perfection, and limit-point sets behave inside metric spaces.
:::

---

## 1. Rudin Example 2.5 — Explicit Enumeration of the Integers

In Section 2.5 (p. 25), Rudin shows that the integers $\mathbb{Z} = \{0, \pm 1, \pm 2, \dots\}$ are countable by defining an explicit bijection $f : \mathbb{N} \to \mathbb{Z}$ (with $\mathbb{N} = \{1, 2, 3, \dots\}$):

$$
f(n) =
\begin{cases}
\frac{n-1}{2} & \text{if } n \text{ is odd,} \\
-\frac{n}{2} & \text{if } n \text{ is even.}
\end{cases}
$$

* **Sequence trace:** $f(1)=0, f(2)=-1, f(3)=1, f(4)=-2, f(5)=2, \dots$ alternates between nonnegative and negative integers, hitting every integer once (`1-1` and `onto`).
* **Exam utility:** Combined with [[rudin-countability-bridge]], this indexing trick anchors [[rudin-ch2-ex-01]] and [[rudin-ch2-ex-02]] when interleaving positive and negative indices.

---

## 2. Rudin Example 2.21 (a)–(h) — Topological Classification Table

All definitions come from [[neighborhoods-limit-points-and-open-closed-sets]] ($E'$ denotes limit points, $E^\circ$ interior, $\overline{E} = E \cup E'$ closure).

| Case | Ambient Space $X$ | Subset $E$ | Limit Points $E'$ | Interior $E^\circ$ | Open? | Closed? | Perfect? | Bounded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **(a)** | $\mathbb{R}^2$ (Euclidean) | Closed disc $\{z : \lvert z \rvert \le 1\}$ | $E$ | Open disc $\{z : \lvert z \rvert < 1\}$ | No | Yes | Yes | Yes |
| **(b)** | $\mathbb{R}^2$ (Euclidean) | Open disc $\{z : \lvert z \rvert < 1\}$ | Closed disc $\{z : \lvert z \rvert \le 1\}$ | $E$ | Yes | No | No | Yes |
| **(c)** | $\mathbb{R}^2$ (Euclidean) | Singleton / Finite set $\{z_1, \dots, z_m\}$ | $\emptyset$ | $\emptyset$ | No | Yes | No | Yes |
| **(d)** | $\mathbb{R}^1$ (Euclidean) | All integers $\mathbb{Z}$ | $\emptyset$ | $\emptyset$ | No | Yes | No | No |
| **(e)** | $\mathbb{R}^1$ vs $X = \{1/n\} \cup \{0\}$ | $E = \{1/n : n \in \mathbb{N}\}$ | $\{0\}$ | $\emptyset$ (in $\mathbb{R}^1$) | No | No | No | Yes |
| **(f)** | $\mathbb{R}^2$ (Euclidean) | Half-open segment $(a, b]$ in $\mathbb{R}^1$ (Rudin 2.21(f)) | $[a, b]$ | $(a, b)$ | No | No | No | Yes |
| **(g)** | Discrete space $X$ ($d(x,y)=1$ if $x\ne y$) | Any $E \subseteq X$ | $\emptyset$ | $E$ | Yes | Yes | Only $\emptyset$ | Yes |
| **(h)** | $\mathbb{R}^1$ (Euclidean) | Rational numbers $\mathbb{Q}$ | $\mathbb{R}^1$ | $\emptyset$ | No | No | No | No |

---

## 3. Essential Verification Notes on Edge Cases

:::info[Case (b) vs. General Metric Spaces]
In $\mathbb{R}^2$, the closure of the open unit ball $B_1(0) = \{z : |z| < 1\}$ is the closed unit disc $\{z : |z| \le 1\}$. However, [[pitfall-open-closed-and-ball-closure]] shows that in a discrete metric space or in [[relative-openness-in-subspaces]], $\overline{B_r(x)}$ can be strictly smaller than $\{y : d(x, y) \le r\}$.
:::

* **Why (a) is Perfect:** Every point $z \in E$ has $B_r(z)$ meeting $E \setminus \{z\}$ inside the radial direction toward the origin, so $E' = E$ and $E$ is closed.
* **Why (e) is Neither Open nor Closed in $\mathbb{R}^1$:** $0 \in E' \setminus E$ prevents closedness, and no open interval around $1/n$ fits in $E$, preventing openness. Note also that $1$ is an isolated point since $(1 - 1/2, 1 + 1/2) \cap E = \{1\}$.
* **Why (c) and (d) are Closed despite having $E' = \emptyset$:** The condition $E' \subseteq E$ reads $\emptyset \subseteq E$, which holds vacuously for every set!
* **Why (h) fails both Openness and Closedness:** Every neighborhood $(x-\delta, x+\delta)$ in $\mathbb{R}^1$ contains both rationals and irrationals (by [[archimedean-property-and-density-of-q]]), so $\mathbb{Q}' = \mathbb{R}^1 \not\subseteq \mathbb{Q}$ and $\mathbb{Q}^\circ = \emptyset$.

> **Next:** Compare these benchmarks directly with [[open-closed-duality-and-arbitrary-unions]] and test yourself using [[ch08-exam-cheatsheet-and-counterexamples]].
