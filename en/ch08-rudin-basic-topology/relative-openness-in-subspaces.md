---
uid: MK-8FN889
kind: assertion
subtype: theorem
slug: relative-openness-in-subspaces
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۲۹–۲.۳۰ — باز بودن نسبی در زیرفضای متری
title_en: 2.29–2.30 — Relative Openness in Metric Subspaces
aliases: []
slogan_fa: زیرمجموعه در زیرفضا باز است اگر و تنها اگر اشتراک زیرفضا با یک مجموعهٔ باز در فضای کل باشد
slogan_en: A subset is open relative to a subspace Y iff it equals Y intersected with an open set of X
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
  - rudin-pma-3e#Sec2.29-2.30:p35-36
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - open-closed-duality-and-arbitrary-unions
tags:
  - subspace-topology
  - relative-openness
  - open-set
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Because every subset $Y$ of a metric space $X$ is itself a metric space under the restricted distance, a set $E \subseteq Y$ can be open inside $Y$ without being open inside $X$—for example, a segment $(a, b)$ is open in $\mathbb{R}^1$ but not in $\mathbb{R}^2$. Rudin 2.30 gives an exact geometric recipe: the relatively open subsets of $Y$ are precisely the slices $Y \cap G$ cut out by open subsets $G$ of $X$.
:::

---

## 1. Relative Openness and Subspace Characterization (Rudin 2.29–2.30)

:::definition[Open Relative to a Subspace]{#definition}
(Rudin Remark 2.29, p. 35.) Suppose $E \subseteq Y \subseteq X$, where $X$ is a metric space. We say that $E$ is :cloze[open relative to Y]{hint="open inside the subspace Y"} if to each $p \in E$ there is associated a real number $r > 0$ such that
$$
q \in E \qquad \text{whenever } d(p, q) < r \text{ and } q \in Y.
$$
:::

:::theorem[Characterization of Relative Openness]{#statement}
(Rudin Theorem 2.30, p. 36.) Suppose :hyp[$Y \subseteq X$ is a subspace of a metric space $X$]{#H1}. Then :goal[a subset $E$ of $Y$ is open relative to $Y$ if and only if $E = Y \cap G$ for some open subset $G$ of $X$]{#G1}.
:::

:::proof[Proof of Rudin Theorem 2.30]{foldable}
Suppose $E$ is open relative to $Y$. To each $p \in E$ there is a positive number $r_p$ such that the conditions $d(p, q) < r_p$ and $q \in Y$ imply that $q \in E$. Let $V_p$ be the set of all $q \in X$ such that $d(p, q) < r_p$, and define
$$
G = \bigcup_{p \in E} V_p.
$$
Then $G$ is an open subset of $X$, by Theorems 2.19 and 2.24(a) ([[neighborhoods-open-and-infinite-limit-points]] and [[open-closed-duality-and-arbitrary-unions]]).

Since $p \in V_p$ for all $p \in E$, it is clear that $E \subseteq G \cap Y$. By our choice of $V_p$, we have $V_p \cap Y \subseteq E$ for every $p \in E$, so that $G \cap Y \subseteq E$. Thus $E = G \cap Y$, proving the forward direction.

Conversely, suppose $G$ is open in $X$ and $E = G \cap Y$. Every $p \in E$ belongs to $G$, so $p$ has a neighborhood $V_p \subseteq G$ in $X$. Then $V_p \cap Y \subseteq G \cap Y = E$, so that $E$ is open relative to $Y$.
:::

---

## 2. Concrete Subspace Examples

* **Segment in the plane (Rudin 2.21(g) and 2.29):** Let $X = \mathbb{R}^2$, $Y = \mathbb{R}^1 \times \{0\}$, and $E = (a, b) \times \{0\}$. No 2-dimensional disk lies in $E$, so $E$ is not open in $\mathbb{R}^2$; yet $E = Y \cap \bigl((a, b) \times (-1, 1)\bigr)$, so $E$ is open relative to $Y$.
* **Half-open interval in a closed interval:** Let $X = \mathbb{R}$, $Y = [0, 2]$, and $E = [0, 1)$. Although $[0, 1)$ is not open in $\mathbb{R}$, we have
$$
[0, 1) = [0, 2] \cap (-1, 1),
$$
where $(-1, 1)$ is open in $\mathbb{R}$. By Theorem 2.30, $[0, 1)$ is open relative to $[0, 2]$ (see also [[pitfall-open-closed-and-ball-closure]]).

Note that openness and closedness depend on the ambient space $Y$; by contrast, compactness turns out to be an intrinsic property (see [[intrinsic-nature-of-compactness]]).
