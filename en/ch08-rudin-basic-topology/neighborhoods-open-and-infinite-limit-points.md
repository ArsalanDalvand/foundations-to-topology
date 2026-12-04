---
uid: MK-M7H0HA
kind: assertion
subtype: theorem
slug: neighborhoods-open-and-infinite-limit-points
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۱۹–۲.۲۱ — باز بودن همسایگی و بی‌نهایت نقطه در اطراف نقطهٔ حدی
title_en: 2.19–2.21 — Every Neighborhood Is Open and Limit Points Yield Infinitely Many Points
aliases: []
slogan_fa: هر همسایگی یک مجموعهٔ باز است و هر همسایگی نقطهٔ حدی شامل بی‌نهایت نقطه از مجموعه است
slogan_en: Every neighborhood is open and every neighborhood of a limit point contains infinitely many points of the set
msc_primary: '54E35'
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
  - rudin-pma-3e#Sec2.19-2.21:p32-33
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - neighborhoods-limit-points-and-open-closed-sets
tags:
  - neighborhood
  - open-set
  - limit-point
  - finite-set
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Two foundational consequences follow immediately from the triangle inequality and the strict inequality in $N_r(p)$. First, every open ball $N_r(p)$ has room around every one of its points, so every neighborhood is itself an open set. Second, a limit point cannot be approached by only finitely many points of $E$; otherwise we could shrink the ball below the smallest positive distance and isolate $p$.
:::

---

## 1. Formal Statements (Rudin 2.19–2.20)

:::theorem[Every Neighborhood Is Open]{#statement}
(Rudin Theorem 2.19, p. 32.) Let :hyp[$(X, d)$ be a metric space, $p \in X$, and $r > 0$]{#H1}. Then :goal[every neighborhood $N_r(p)$ is an open set]{#G1}.
:::

:::proof[Proof of Rudin Theorem 2.19]{foldable}
Consider a neighborhood $E = N_r(p)$, and let $q$ be any point of $E$. Then $d(p, q) < r$, so there is a positive real number $h$ such that
$$
d(p, q) = r - h.
$$
For all points $s \in X$ such that $d(q, s) < h$, the triangle inequality gives
$$
d(p, s) \le d(p, q) + d(q, s) < r - h + h = r,
$$
so that $s \in E$. Thus $N_h(q) \subseteq E$, meaning $q$ is an interior point of $E$. Since $q \in E$ was arbitrary, $E$ is open.
:::

:::theorem[Neighborhoods of a Limit Point Contain Infinitely Many Points]{#theorem-limit-points-infinite}
(Rudin Theorem 2.20, p. 32–33.) If :hyp[$p$ is a limit point of a subset $E$ of a metric space $X$]{#H2}, then :goal[every neighborhood of $p$ contains infinitely many points of $E$]{#G2}.
:::

:::corollary[Finite Point Sets Have No Limit Points]{#corollary-finite-no-limit-points}
(Rudin Corollary to 2.20, p. 33.) A finite point set has no limit points.
:::

:::proof[Proof of Rudin Theorem 2.20 and Corollary]{foldable}
Suppose there is a neighborhood $N$ of $p$ which contains only a finite number of points of $E$. Let $q_1, \dots, q_n$ be those points of $N \cap E$ which are distinct from $p$. (If no such points exist, $N$ already violates Definition 2.18(b).) Put
$$
r = \min_{1 \le m \le n} d(p, q_m),
$$
the smallest of the numbers $d(p, q_1), \dots, d(p, q_n)$. The minimum of a finite set of positive numbers is clearly positive, so $r > 0$.

The neighborhood $N_r(p)$ contains no point $q$ of $E$ such that $q \neq p$, so that $p$ is not a limit point of $E$. This contradiction establishes the theorem.

For the Corollary, if $E$ is finite, then no neighborhood of any point $p \in X$ can contain infinitely many points of $E$, so $E$ has no limit points.
:::

---

## 2. Worked Classification Table (Rudin 2.21)

Rudin 2.21 (p. 33) tests these definitions on seven subsets of $\mathbb{R}^2$ (noting that (d), (e), and (g) may also be viewed as subsets of $\mathbb{R}^1$):

| Example in $\mathbb{R}^2$ | Closed | Open | Perfect | Bounded | Key Note |
| :--- | :---: | :---: | :---: | :---: | :--- |
| (a) $\{z \in \mathbb{C} : \lvert z \rvert < 1\}$ | No | Yes | No | Yes | Open unit disk; boundary points $\lvert z \rvert = 1$ are missing limit points |
| (b) $\{z \in \mathbb{C} : \lvert z \rvert \le 1\}$ | Yes | No | Yes | Yes | Closed unit disk; every point is a limit point |
| (c) A finite nonempty set | Yes | No | No | Yes | No limit points by 2.20 Corollary; Bergman notes "nonempty" since $\emptyset$ is open |
| (d) $\mathbb{Z}$ | Yes | No | No | No | All points are isolated; no limit points |
| (e) $\{1/n : n = 1, 2, 3, \dots\}$ | No | No | No | Yes | *Has* limit point $z = 0$, but *contains* no limit point of itself |
| (f) $\mathbb{C}$ (that is, $\mathbb{R}^2$) | Yes | Yes | Yes | No | Both open and closed (clopen) |
| (g) The segment $(a, b)$ | No | — | No | Yes | Not open in $\mathbb{R}^2$, but open in $\mathbb{R}^1$ (see [[relative-openness-in-subspaces]]) |

Rudin stresses in (e) the crucial distinction between **having** a limit point ($0$ is a limit point of $\{1/n\}$) and **containing** one (no element of $\{1/n\}$ is a limit point of $\{1/n\}$).
