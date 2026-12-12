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
  - steen-seebach-topology#Ex1-3:p41-42
  - steen-seebach-topology#Ex134:p151-152
  - alcock-think-analysis#Sec2.10:p27-30
  - cummings-real-analysis#Sec5.1-5.2:p137-144
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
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
* **False intuition 2 (ball closure):** Assuming the closure $\overline{B(x, r)}$ of an open ball $B(x, r) = N_r(x) = \{y \in X : d(x, y) < r\}$ always equals the closed ball $\{y \in X : d(x, y) \le r\}$.
* **False intuition 3 (absolute openness):** Declaring a set "not open" without checking which ambient space $Y$ is being used.
* **Root cause:** Euclidean habits on $\mathbb{R}^k$ hide how differently metric definitions behave in general metric spaces and subspaces.
:::

---

## 1. Motivation, Plain-Language Core, and Game Semantics

Why do students keep repeating "if it's not open, it must be closed" or replacing $\overline{B(x, 1)}$ with $\{y : d(x, y) \le 1\}$? Both shortcuts work so often on connected Euclidean spaces that we forget they are **not** theorems of metric spaces!

**In plain terms:** Sets are not doors—they can stand open and closed at once (clopen), or be neither. And taking the closure of an open ball only adds its limit points, which may fall far short of the entire $\{y : d(x, y) \le r\}$ ball.:sidenote[Cummings (2019, §5.1–5.2, pp. 137–144) warns explicitly against the "open vs. closed door" fallacy and uses Example 5.2 to show that the empty set is vacuously open and closed.]

* **Game Semantics (Why Non-Open $\neq$ Closed):** To refute openness of $E$, the **Adversary** ($\forall$) only needs *one* point $p \in E$ with no inner ball $N_r(p) \subseteq E$. That single point does **not** help the **Prover** ($\exists$) prove $E$ captures all its limit points!

---

## 2. Immediate Counterexamples (Rudin 2.21, Cummings §5.1–5.2, and Discrete Spaces)

### Trap 1: Clopen Sets and Sets That Are Neither

* **Both open and closed (clopen):** In *every* metric space $X$, both $\emptyset$ and $X$ are open and closed (Cummings §5.1 Ex. 5.2; Rudin 2.21(f) for $\mathbb{R}^2$). In any discrete metric space (Steen–Seebach Ex. 1–3), *every* subset is clopen!
* **Neither open nor closed:** In $\mathbb{R}$, the half-open interval $[0, 1)$, $\mathbb{Q}$, and $\{1/n : n \in \mathbb{N}\}$ (Rudin 2.21(e)) are neither open nor closed.

### Trap 2: Discrete Metric $\overline{B(x, 1)} \neq \{y : d(x, y) \le 1\}$

Always, $\overline{B(x, r)} \subseteq \{y \in X : d(x, y) \le r\}$ because the closed ball is closed ([[closure-of-a-set-and-supremum-membership]]). However, the reverse inclusion fails catastrophically outside normed spaces.:sidenote[Steen–Seebach (Ex. 134, pp. 151–152) gives another striking failure on R using min(d, 1): closure of B_1(0) is the closed interval from -1 to 1, whereas {x : min(d(0,x),1) <= 1} is all of R!]

Let $X$ be any set with at least two points equipped with the **discrete metric** ($d(x, y) = 1$ if $x \neq y$, and $0$ if $x = y$). Fix $x \in X$ and radius $r = 1$:
$$
B(x, 1) = N_1(x) = \{y \in X : d(x, y) < 1\} = \{x\}.
$$
Because every finite set is closed ([[neighborhoods-open-and-infinite-limit-points]]), $\overline{B(x, 1)} = \{x\}$. Yet the closed ball of radius $1$ is the whole space:
$$
\{y \in X : d(x, y) \le 1\} = X \neq \{x\}.
$$

### Trap 3: Relative Openness in Subspaces

In $X = \mathbb{R}$, $[0, 1)$ is not open because $0$ has no $\mathbb{R}$-ball inside $[0, 1)$. Yet inside $Y = [0, 2]$, $[0, 1) = [0, 2] \cap (-1, 1)$ **is** open relative to $[0, 2]$ by [[relative-openness-in-subspaces]] (Rudin 2.30).

---

## 3. Triad of Examples, Stress-Test, and Converse Check

| Role | Space $(X, d)$ and Ball $B(x, 1)$ | $\overline{B(x, 1)}$ vs. $\{y : d(x, y) \le 1\}$ | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | $(\mathbb{R}^2, d_2)$, $B(\mathbf{0}, 1)$ | Equal: both give $\{z : \lvert z \rvert \le 1\}$ | Normed linear scaling pushes points toward the sphere |
| **Boundary** | Discrete $X$ ($\lvert X \rvert \ge 2$), $B(x, 1)$ | Strict gap: $\{x\} \subsetneq X$ | All points at distance $1$ stay isolated from $x$ |
| **Near-Miss** | Subspace $Y = \{0\} \cup [1, 2] \subseteq \mathbb{R}$, $B_Y(0, 1)$ | Strict gap: $\{0\} \subsetneq \{0, 1\}$ | A gap in the ambient line breaks ball-closure equality |

| Modification | Does $\overline{B(x, r)} = \{y : d(x, y) \le r\}$ Hold? | Reason |
| :--- | :--- | :--- |
| Discrete metric with radius $r = 1/2$ | Holds trivially | Both sets equal $\{x\}$ |
| Discrete metric with radius $r = 1$ ($\lvert X \rvert \ge 2$) | **Fails** | $\overline{B(x, 1)} = \{x\}$ while $\{y : d(x, y) \le 1\} = X$ |
| Bounded metric $\min(\lvert x - y \rvert, 1)$ on $\mathbb{R}$, $r = 1$ | **Fails** | $\overline{B(0, 1)} = [-1, 1]$ while $\{y : d(0, y) \le 1\} = \mathbb{R}$ |

* **Is the converse true?** The inclusion $\overline{B(x, r)} \subseteq \{y \in X : d(x, y) \le r\}$ holds in *every* metric space. Does the converse inclusion $\{y \in X : d(x, y) \le r\} \subseteq \overline{B(x, r)}$ hold in general? **No**, as both the discrete metric and $Y = \{0\} \cup [1, 2]$ prove (Alcock §2.10 warns against assuming converses without proof!).:sidenote[Alcock (2014, §2.10, pp. 27–30) emphasizes that one direction of a set inclusion never grants the reverse direction without an independent proof.]

---

## 4. Prevention Checklist

1. Never deduce "$E$ is closed" from "$E$ is not open"; test $E' \subseteq E$ or "$E^c$ is open" directly ([[open-closed-duality-and-arbitrary-unions]]).
2. Never replace $\overline{B(x, r)}$ with $\{y : d(x, y) \le r\}$ unless you are in a normed space like $\mathbb{R}^k$ where scaling proves the reverse inclusion.
3. Always name the ambient space $Y$ before classifying a subset as open, closed, or clopen.

:::quick-check[Does the closure of an open unit ball always equal the closed unit ball?]{answer="false"}
False: in any discrete metric space with at least two points, $\overline{B(x, 1)} = \{x\}$ while $\{y \in X : d(x, y) \le 1\} = X$.
:::

:::tip[30-Second Takeaway]
Sets are not doors: $\emptyset$ and $X$ (and every subset of a discrete space) are clopen, while $[0, 1)$ and $\{1/n\}$ in $\mathbb{R}$ are neither. Moreover, $\overline{B(x, r)} \subseteq \{y : d(x, y) \le r\}$ always holds, but equality fails in discrete metrics ($\overline{B(x, 1)} = \{x\} \neq X$) and disconnected subspaces like $\{0\} \cup [1, 2]$.
:::
