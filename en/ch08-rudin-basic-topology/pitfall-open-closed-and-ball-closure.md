---
uid: MK-R9Y32V
kind: pitfall
subtype: misconception
slug: pitfall-open-closed-and-ball-closure
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۲۱–۲.۳۰ — دام باز و بسته نبودن دوگانه و بستار گوی باز
title_en: 2.21–2.30 — Pitfall Open-Closed Dichotomy and Closure of Open Balls
aliases: []
slogan_fa: مجموعه‌ها مانند در نیستند که یا باز باشند یا بسته؛ و بستار گوی باز لزوماً با گوی بسته برابر نیست
slogan_en: Sets can be both or neither open and closed, and the closure of an open ball need not equal the closed ball
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: evaluate
bloom_knowledge: metacognitive
dok: 3
sources:
  - rudin-pma-3e#Sec2.21-2.30:p33-36
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - closure-of-a-set-and-supremum-membership
  - relative-openness-in-subspaces
tags:
  - pitfall
  - open-set
  - closed-set
  - discrete-metric
  - ball-closure
  - stage1-english
---

:::pitfall[Three Classic Metric Topology Traps]{#pitfall}
* **False intuition 1 (sets are like doors):** Assuming every subset $E \subseteq X$ is either open or closed, never both and never neither.
* **False intuition 2 (ball closure):** Assuming the closure $\overline{N_r(p)}$ of an open ball $\{q \in X : d(p, q) < r\}$ always equals the closed ball $\{q \in X : d(p, q) \le r\}$.
* **False intuition 3 (absolute openness):** Declaring a set "not open" without checking which ambient space $Y$ is being used.
* **Root cause:** Euclidean habits on $\mathbb{R}^k$ hide how drastically metric definitions behave in general metric spaces and subspaces.
:::

---

## 1. Immediate Counterexamples (Rudin 2.21 and Supplementary Olmsted / Pugh Examples)

### Trap 1: Clopen Sets and Sets That Are Neither

* **Both open and closed (clopen):** In *every* metric space $X$, both $\emptyset$ and $X$ are open and closed (see Rudin 2.21(f) for $\mathbb{R}^2$). In a discrete metric space, *every* subset is clopen!
* **Neither open nor closed:** In $\mathbb{R}$, the half-open interval $[0, 1)$, the rationals $\mathbb{Q}$, and $\{1/n : n \in \mathbb{N}\}$ (Rudin 2.21(e)) are neither open nor closed.

### Trap 2: Closure of an Open Ball vs. Closed Ball

*Supplementary counterexample (Pugh Ch. 2 / Olmsted):* Always, $\overline{N_r(p)} \subseteq \{q \in X : d(p, q) \le r\}$ because the closed ball is closed. However, equality can fail catastrophically.

Let $X$ be any set with at least two points equipped with the **discrete metric** ($d(p, q) = 1$ if $p \neq q$, and $0$ if $p = q$). Fix $p \in X$ and radius $r = 1$:
$$
N_1(p) = \{q \in X : d(p, q) < 1\} = \{p\}.
$$
Because every finite set is closed ([[neighborhoods-open-and-infinite-limit-points]]), $\overline{N_1(p)} = \{p\}$. Yet the closed ball of radius $1$ is
$$
\{q \in X : d(p, q) \le 1\} = X \neq \{p\}.
$$

### Trap 3: Relative Openness in Subspaces

In $X = \mathbb{R}$, the half-open interval $[0, 1)$ is not open because $0$ is not an interior point in $\mathbb{R}$. Yet inside the subspace $Y = [0, 2]$,
$$
[0, 1) = [0, 2] \cap (-1, 1),
$$
so $[0, 1)$ **is** open relative to $[0, 2]$ by [[relative-openness-in-subspaces]] (Rudin 2.30).

---

## 2. Prevention Checklist

1. Never deduce "$E$ is closed" from "$E$ is not open"; check $E' \subseteq E$ or "$E^c$ is open" directly ([[open-closed-duality-and-arbitrary-unions]]).
2. Never replace $\overline{N_r(p)}$ with $\{q : d(p, q) \le r\}$ unless you are in a space (such as $\mathbb{R}^k$ with the Euclidean metric) where the reverse inclusion is proved.
3. Always specify the ambient space $Y$ before declaring a subset open, closed, or isolated.

:::quick-check[Does the closure of an open unit ball always equal the closed unit ball?]{answer="false"}
False: in any discrete metric space with at least two points, $\overline{N_1(p)} = \{p\}$ while $\{q \in X : d(p, q) \le 1\} = X$.
:::
