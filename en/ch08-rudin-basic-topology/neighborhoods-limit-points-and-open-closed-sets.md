---
uid: MK-Y2MZ2Z
kind: concept
subtype: structure
slug: neighborhoods-limit-points-and-open-closed-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۱۸ — همسایگی، نقطهٔ حدی و مجموعه‌های باز و بسته
title_en: 2.18 — Neighborhoods, Limit Points, and Open and Closed Sets
aliases: []
slogan_fa: تعاریف بنیادی توپولوژی متری شامل گوی باز، نقطهٔ حدی، نقطهٔ منزوی، نقطهٔ درونی، مجموعهٔ باز، بسته، کراندار، چگال و کامل
slogan_en: Core metric topology definitions including neighborhoods, limit points, open, closed, bounded, dense, and perfect sets
msc_primary: '54E35'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec2.18:p32
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - metric-spaces-and-standard-examples
tags:
  - neighborhood
  - limit-point
  - open-set
  - closed-set
  - perfect-set
  - dense-set
  - rudin
  - stage1-english
---

:::abstract[Motivation and Mental Picture]
Once a set $X$ carries a metric $d$, we can formalize what it means for a point to sit strictly inside a set, to be approached arbitrarily closely by points of a set, or to stand isolated from the rest. Rudin 2.18 packages all ten core topological vocabulary terms of metric spaces into a single unified definition built solely from open balls (neighborhoods).
:::

---

## 1. Formal Definitions (Rudin 2.18)

:::definition[Ten Core Metric Topology Terms]{#definition}
(Rudin 2.18, p. 32.) Let $X$ be a metric space. All points and sets mentioned below are understood to be elements and subsets of $X$.

* **(a) Neighborhood:** A :cloze[neighborhood]{hint="open ball of radius r around p"} of a point $p$ is a set $N_r(p)$ consisting of all points $q \in X$ such that $d(p, q) < r$ (for some $r > 0$). The number $r$ is called the **radius** of $N_r(p)$.
* **(b) Limit point:** A point $p$ is a **limit point** of the set $E$ if every neighborhood of $p$ contains a point $q \neq p$ such that $q \in E$.
* **(c) Isolated point:** If $p \in E$ and $p$ is not a limit point of $E$, then $p$ is called an **isolated point** of $E$.
* **(d) Closed set:** $E$ is **closed** if every limit point of $E$ is a point of $E$.
* **(e) Interior point:** A point $p$ is an **interior point** of $E$ if there is a neighborhood $N$ of $p$ such that $N \subseteq E$.
* **(f) Open set:** $E$ is **open** if every point of $E$ is an interior point of $E$.
* **(g) Complement:** The **complement** of $E$ (denoted by $E^c$) is the set of all points $p \in X$ such that $p \notin E$.
* **(h) Perfect set:** $E$ is **perfect** if $E$ is closed and if every point of $E$ is a limit point of $E$.
* **(i) Bounded set:** $E$ is **bounded** if there is a real number $M$ and a point $q \in X$ such that $d(p, q) < M$ for all $p \in E$.
* **(j) Dense set:** $E$ is **dense in $X$** if every point of $X$ is a limit point of $E$, or a point of $E$ (or both).
:::

Rudin notes immediately that in $\mathbb{R}^1$ neighborhoods are segments $(p - r, p + r)$, whereas in $\mathbb{R}^2$ neighborhoods are interiors of circles.

:::remark[Terminology and Ambient Space Caution]{foldable}
*Supplementary notes (Bergman, Comments to p. 32):*
1. **Neighborhood vs. open ball:** In general topology, a "neighborhood" of $p$ means any set containing an open set around $p$. In Rudin, $N_r(p)$ always specifically means the **open ball** $\{q \in X : d(p, q) < r\}$ with $r > 0$.
2. **Ambient space dependence:** Whether a set is open, closed, or has isolated points depends on the ambient metric space $X$ (see [[relative-openness-in-subspaces]]).
:::

---

## 2. Supplementary Point Taxonomy (Francis Su)

*Supplementary mental model (Francis Su, Real Analysis Lectures):* For any subset $E \subseteq X$, every point $p \in X$ can be classified by probing it with arbitrarily small neighborhoods $N_r(p)$:

| Point Type | Membership in $E$? | Neighborhood Probe $N_r(p)$ | Global Set Property Driven by It |
| :--- | :--- | :--- | :--- |
| Interior point | Must have $p \in E$ | Some $N_r(p) \subseteq E$ | $E$ is **open** iff every $p \in E$ is interior |
| Limit point | May have $p \in E$ or $p \notin E$ | Every $N_r(p)$ hits $E \setminus \{p\}$ | $E$ is **closed** iff $E$ captures all its limit points |
| Isolated point | Must have $p \in E$ | Some $N_r(p)$ satisfies $N_r(p) \cap E = \{p\}$ | $E$ is **perfect** iff $E$ is closed with no isolated points |

---

## 3. Quick Litmus Test and Canonical Examples

1. To test whether $p$ is an **interior point** of $E$, you need only **one** radius $r > 0$ with $N_r(p) \subseteq E$.
2. To test whether $p$ is a **limit point** of $E$, you must check **every** radius $r > 0$, and the witness $q \in N_r(p) \cap E$ must satisfy $q \neq p$.
3. Notice that "closed" and "open" are **not** logical negations of each other (see [[pitfall-open-closed-and-ball-closure]]).

* **Canonical examples:** $\mathbb{Q}$ is **dense** in $\mathbb{R}$ by [[archimedean-property-and-density-of-q]]. The set $E = \{1/n : n \in \mathbb{N}\}$ in $\mathbb{R}$ consists entirely of isolated points, yet $0$ is a limit point of $E$ not in $E$, so $E$ is neither open nor closed.
* **Non-example of a perfect set:** Every finite nonempty set in $\mathbb{R}$ is closed, yet fails to be perfect because every point is isolated (see [[neighborhoods-open-and-infinite-limit-points]]).

:::question[Learner-Generated Example]
In $\mathbb{R}$ with the Euclidean metric, construct a subset $E \subseteq \mathbb{R}$ that is bounded, contains infinitely many limit points, and also contains at least one isolated point.
:::
