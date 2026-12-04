---
uid: MK-BE29DQ
kind: assertion
subtype: theorem
slug: equivalence-relations-and-partitions
status: canonical
schema_version: 2.0.0
lang: en
title_fa: روابط هم‌ارزی و افرازها
title_en: Equivalence Relations and Partitions
aliases: []
slogan_fa: تناظر یک‌به‌یک میان روابط هم‌ارزی و افرازهای یک مجموعه
slogan_en: One-to-one correspondence between equivalence relations and partitions
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec7
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_depends_sig:
  - relations-domain-and-range
rel_requires:
  - relations-domain-and-range
tags:
  - set-theory
  - equivalence-relations
  - partitions
  - quotient-set
  - theorem
  - stage1-english
---

:::abstract[Core Message and Intuition]
An equivalence relation in a set $X$ groups elements that behave identically under a reflexive, symmetric, and transitive rule (see [[relations-domain-and-range]]). Halmos (§7) proves that equivalence relations in $X$ and partitions of $X$ are two faces of the same structure: forming equivalence classes and forming the relation induced by a partition are exact inverses of one another.
:::

---

## 1. Equivalence Classes, Quotient Sets, and Partitions

Let $R$ be an equivalence relation in a set $X$ (Halmos §7). For each $x \in X$, the *equivalence class* of $x$ with respect to $R$, denoted $x/R$, is the set of all $y \in X$ such that $xRy$. The set of all equivalence classes is denoted $X/R$ (pronounced "$X$ modulo $R$" or "$X \bmod R$").

A *partition* of $X$ is a disjoint collection $\mathcal{C}$ of non-empty subsets of $X$ whose union is $X$. Given a partition $\mathcal{C}$ of $X$, Halmos defines the *induced relation* $X/\mathcal{C}$ in $X$ by writing $x\,(X/\mathcal{C})\,y$ just in case $x$ and $y$ belong to the same set in $\mathcal{C}$.

---

## 2. Formal Statement

:::theorem[Equivalence Relations and Partitions (Halmos Section 7)]{#statement}
Let :hyp[$X$ be a set]{#H1}.

1. If :hyp[$R$ is an equivalence relation in $X$]{#H2}, then :goal[the set of equivalence classes $X/R$ is a partition of $X$ whose induced relation is $R$]{#G1}:

$$
X/(X/R) = R.
$$

2. If :hyp[$\mathcal{C}$ is a partition of $X$]{#H3}, then :goal[the induced relation $X/\mathcal{C}$ is an equivalence relation in $X$ whose set of equivalence classes is $\mathcal{C}$]{#G2}:

$$
X/(X/\mathcal{C}) = \mathcal{C}.
$$
:::

---

## 3. Extreme Examples and Boundary Notes

* **Equality in $X$:** Each equivalence class is a singleton $\{x\}$, so $X/R = \{\{x\} : x \in X\}$ is the finest partition of $X$ (Halmos §7).
* **Universal relation $X \times X$:** For non-empty $X$, the entire set $X$ is the only equivalence class, giving the coarsest partition $\{X\}$.
* **Why partition blocks must be non-empty:** By reflexivity, every equivalence class $x/R$ contains $x$ and is therefore non-empty; omitting non-emptiness from the definition of a partition would allow $\emptyset \in \mathcal{C}$ and break the exact bijection $X/(X/\mathcal{C}) = \mathcal{C}$.

---

## 4. Formal Proof

:::proof[Proof Sketch / Verification (Halmos Section 7)]{foldable}
**Part 1 (From $R$ to $X/R$):** Let $R$ be an equivalence relation in $X$. By reflexivity, every $x \in X$ belongs to $x/R$, so each equivalence class is non-empty and the union of all equivalence classes is $X$.

Suppose $z \in (x/R) \cap (y/R)$. Then $xRz$ and $yRz$; by symmetry $zRy$, and by transitivity $xRy$. Consequently, any $w \in x/R$ satisfies $yRx$ and $xRw$, giving $yRw$ (so $x/R \subseteq y/R$), and symmetrically $y/R \subseteq x/R$.

Thus any two equivalence classes with a common element are identical, so distinct classes are disjoint; hence $X/R$ is a partition of $X$. By definition, $x$ and $y$ lie in the same class of $X/R$ if and only if $xRy$, so $X/R$ induces $R$.

**Part 2 (From $\mathcal{C}$ to $X/\mathcal{C}$):** Let $\mathcal{C}$ be a partition of $X$, and consider $X/\mathcal{C}$. Since $\bigcup \mathcal{C} = X$, each $x \in X$ belongs to some set in $\mathcal{C}$, so $x$ and $x$ lie in the same set (reflexivity). Symmetry holds immediately.

If $x, y$ share a set in $\mathcal{C}$ and $y, z$ share a set in $\mathcal{C}$, disjointness of $\mathcal{C}$ forces those sets to coincide, so $x$ and $z$ share a set (transitivity). Finally, the equivalence class of each $x \in X$ under $X/\mathcal{C}$ is precisely the set in $\mathcal{C}$ to which $x$ belongs, so $X/(X/\mathcal{C}) = \mathcal{C}$. $\blacksquare$
:::
