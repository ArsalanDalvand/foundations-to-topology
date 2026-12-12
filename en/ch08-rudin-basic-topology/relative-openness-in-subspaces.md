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
  - steen-seebach-topology#Ex30:p59-60
  - silvia-companion-1999#Ch3:p88-93
  - bergman-m104-qa#bqa-39:p35-36
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-06T12:00:00Z'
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
Every subset $Y$ of a metric space $X$ is a metric space in its own right under the restricted distance. Consequently, a set $E \subseteq Y$ can be open inside $Y$ without being open inside $X$—just as $(1, 2]$ is open in $Y = (0, 2]$ even though it is not open in $\mathbb{R}$. Rudin 2.30 gives the exact recipe: the open subsets of $Y$ are the slices $Y \cap G$ cut out by open sets $G$ of $X$.
:::

---

## 1. Motivation, Game Semantics, and Relative Openness (Rudin 2.29–2.30)

Is a half-open interval $(1, 2]$ ever open? In $\mathbb{R}$, no—any open interval around $2$ spills past $2$. Yet if your entire universe shrinks to $Y = (0, 2]$, there are no points beyond $2$ to spill into!

**In plain terms:** Changing the ambient space $Y$ clips every ball at the border of $Y$, so points right on the edge of $Y$ can suddenly become interior points inside $Y$.:sidenote[Bergman Q&A (bqa-39): there is no absolute openness or closedness; replacing X by Y replaces N_{r,X}(p) with N_{r,Y}(p) = N_{r,X}(p) intersect Y, shifting every definition in 2.18.]

* **Game Semantics (Subspace Restriction):** When checking whether $E$ is open relative to $Y$, the **Adversary** ($\forall$) picks $p \in E$, and the **Prover** ($\exists$) chooses $r > 0$. Now the Adversary can only challenge with points $q$ that *actually belong to $Y$*—points in $X \setminus Y$ are off-limits!

:::definition[Open Relative to a Subspace]{#definition}
(Rudin Remark 2.29, p. 35.) Suppose $E \subseteq Y \subseteq X$, where $X$ is a metric space. We say that $E$ is :cloze[open relative to Y]{hint="open inside the subspace Y"} if to each $p \in E$ there corresponds $r > 0$ such that
$$
q \in E \qquad \text{whenever } d(p, q) < r \text{ and } q \in Y.
$$
:::

:::theorem[Characterization of Relative Openness]{#statement}
(Rudin Theorem 2.30, p. 36.) Suppose :hyp[$Y \subseteq X$ is a subspace of a metric space $X$]{#H1}. Then :goal[a subset $E$ of $Y$ is open relative to $Y$ if and only if $E = Y \cap G$ for some open subset $G$ of $X$]{#G1}.
:::

:::proof[Proof of Rudin Theorem 2.30]{foldable}
Suppose $E$ is open relative to $Y$. For each $p \in E$, pick $r_p > 0$ such that $d(p, q) < r_p$ and $q \in Y$ force $q \in E$. Let $V_p = \{q \in X : d(p, q) < r_p\}$, and set
$$
G = \bigcup_{p \in E} V_p.
$$
By Theorems 2.19 and 2.24(a) ([[neighborhoods-open-and-infinite-limit-points]] and [[open-closed-duality-and-arbitrary-unions]]), $G$ is open in $X$. Since $p \in V_p$ for every $p \in E$, we have $E \subseteq G \cap Y$. Conversely, $V_p \cap Y \subseteq E$ for every $p \in E$ gives $G \cap Y \subseteq E$, so $E = G \cap Y$.

For the converse, suppose $G$ is open in $X$ and $E = G \cap Y$. Any $p \in E$ lies in $G$, so $V_p \subseteq G$ for some neighborhood $V_p$ in $X$. Then $V_p \cap Y \subseteq G \cap Y = E$, so $E$ is open relative to $Y$.
:::

---

## 2. Concrete Visual Intuition: $(1, 2] \subseteq (0, 2]$ and Other Slices

Consider $X = \mathbb{R}$, $Y = (0, 2]$, and $E = (1, 2]$:

```text
X = R:   ----(----0=========1---------(----2----)----->
Y = (0,2]:        (0==================1====2]
G = (1,3):                  (1=============2=========3)
Y ∩ G:                      (1=============2]  = E
```

At $p = 2$, the ambient $\mathbb{R}$-ball $N_{1/2, \mathbb{R}}(2) = (1.5, 2.5)$ crosses $2$, so $E$ is **not** open in $\mathbb{R}$. Inside $Y = (0, 2]$, however, the subspace ball is clipped at the wall $2$:
$$
N_{1/2, Y}(2) = (1.5, 2.5) \cap (0, 2] = (1.5, 2] \subseteq (1, 2].
$$
Equivalently, Theorem 2.30 witnesses $E = Y \cap G$ using $G = (1, 3)$ open in $\mathbb{R}$.:sidenote[Silvia (Ch. 3, pp. 88–93) stresses checking the subspace ball N_{r,Y}(p) = N_{r,X}(p) intersect Y directly at boundary points like p = 2.]

* **Segment in the plane (Rudin 2.21(g) and 2.29):** Let $X = \mathbb{R}^2$, $Y = \mathbb{R}^1 \times \{0\}$, and $E = (a, b) \times \{0\}$. No $2$-ball fits in $E$, yet $E = Y \cap \bigl((a, b) \times (-1, 1)\bigr)$, so $E$ is open in $Y$.
* **Rational clopen cut (Steen–Seebach Ex. 30):** In $Y = \mathbb{Q} \subseteq \mathbb{R}$, the set $E = \{q \in \mathbb{Q} : q^2 < 2\} = \mathbb{Q} \cap (-\sqrt{2}, \sqrt{2})$ is both open and closed in $\mathbb{Q}$, even though it is neither in $\mathbb{R}$.:sidenote[Steen–Seebach (Ex. 30, pp. 59–60): Q is totally disconnected precisely because irrational cuts like (-sqrt(2), sqrt(2)) intersect Q in nontrivial clopen slices.]

---

## 3. Triad of Examples, Stress-Test, and Converse Check

| Role | Space $X$, Subspace $Y$, Set $E$ | Behavior | Lesson |
| :--- | :--- | :--- | :--- |
| **Standard** | $Y = (0, 2] \subseteq \mathbb{R}$, $E = (1, 2]$ | $E = Y \cap (1, 3)$ is open in $Y$, not in $\mathbb{R}$ | Subspace wall protects endpoint $2$ |
| **Boundary** | $Y = \{0\} \cup [1, 2] \subseteq \mathbb{R}$, $E = \{0\}$ | $E = Y \cap (-1/2, 1/2)$ is clopen in $Y$ | Isolated subspace points become open |
| **Near-Miss** | $Y = [0, 2] \subseteq \mathbb{R}$, $E = [0, 1]$ | $1$ has no ball inside $E$ even in $Y$ | Interior endpoints still fail openness |

| Modification | Does Relative Openness Survive? | Reason |
| :--- | :--- | :--- |
| Replace "open" by "closed" in Theorem 2.30 | Survives | Taking complements in $Y$: $F$ closed in $Y$ iff $F = Y \cap K$ for $K$ closed in $X$ |
| Require $G$ in $E = Y \cap G$ to be unique | Fails | Both $G = (1, 3)$ and $G' = (1, 10)$ satisfy $(0, 2] \cap G = (1, 2]$ |
| Switch from openness to compactness | Intrinsic! | Compactness does *not* depend on $Y$ ([[intrinsic-nature-of-compactness]]) |

* **Is the converse true?** Theorem 2.30 gives an iff ($E$ open in $Y \iff E = Y \cap G$ for some $G$ open in $X$). Now ask the ambient converse: if $E$ is open relative to $Y$, must $E$ be open in $X$? **No:** $E = (1, 2]$ is open in $Y = (0, 2]$ yet not open in $\mathbb{R}$ (see also [[pitfall-open-closed-and-ball-closure]]). When *does* openness in $Y$ imply openness in $X$? Precisely when $Y$ itself is open in $X$!

:::tip[30-Second Takeaway]
Openness and closedness are **relative** to the ambient space $Y$: a set $E \subseteq Y$ is open in $Y$ iff $E = Y \cap G$ for some open set $G \subseteq X$. That is why $(1, 2]$ is open in $(0, 2]$ even though it fails openness in $\mathbb{R}$—only compactness stays invariant across ambient spaces.
:::
