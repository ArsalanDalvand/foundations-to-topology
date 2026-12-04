---
uid: MK-J1JRXS
kind: assertion
subtype: theorem
slug: theorem-cantor-power-set
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قضیهٔ کانتور دربارهٔ مجموعهٔ توانی و ناشمارایی
title_en: Cantor's Theorem on Power Sets and Uncountability
aliases: []
slogan_fa: هیچ مجموعه‌ای با مجموعهٔ توانی خود هم‌توان نیست و مجموعهٔ دنباله‌های دودویی ناشماراست
slogan_en: No set is equipotent to its power set, and binary sequences are uncountable
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L3_undergrad_core
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec23
  - rudin-pma-3e#Sec2.14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - equipotence-and-dominance
  - countable-sets-and-infinite-subsets
tags:
  - cantors-theorem
  - power-set
  - diagonal-argument
  - uncountable-sets
  - halmos
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
After seeing that $\mathbb{Z}$, $\mathbb{N} \times \mathbb{N}$, and $\mathbb{Q}$ are all countable ([[countable-union-and-countability-of-q]]), one might guess that every infinite set is countable. Cantor's Theorem (Halmos §23) shatters that guess: taking the power set $\mathcal{P}(X)$ always produces a strictly larger cardinality, yielding an endless hierarchy of infinities and immediately proving that $\{0, 1\}^{\mathbb{N}}$ is uncountable (Rudin Theorem 2.14).
:::

---

## 1. Formal Statement (Halmos §23)

Recall from [[equipotence-and-dominance]] that $Y$ *strictly dominates* $X$, written $X \prec Y$, when $X \precsim Y$ and $X$ is not equivalent to $Y$.

:::theorem[Cantor's Theorem]{#statement}
Let :hyp[$X$ be any set]{#H1}. Then :goal[$X$ is strictly dominated by its power set $\mathcal{P}(X)$, that is, $X \prec \mathcal{P}(X)$]{#G} (Halmos §23).
:::

---

## 2. Uncountability of Binary Sequences (Rudin Theorem 2.14 & Halmos §23)

Because every subset $S \subseteq X$ corresponds bijectively to its characteristic function $\chi_S : X \to \{0, 1\}$ ([[functions-domain-range-and-restriction]]), we have $\mathcal{P}(X) \sim \{0, 1\}^X$, so Cantor's Theorem implies $X \prec \{0, 1\}^X$ for every set $X$.

:::corollary[Uncountability of Binary Sequences]{#cor-binary-sequences}
Let $A = \{0, 1\}^{\mathbb{N}}$ be the set of all infinite sequences whose terms are the digits $0$ and $1$ (such as $1, 0, 0, 1, 0, 1, 1, 1, \dots$). Then $A$ is **uncountable** (Rudin Theorem 2.14, p. 30; Halmos §23 for $2^\omega$).
:::

* **No largest cardinality:** Iterating $\mathcal{P}$ on $\mathbb{N}$ yields an infinite strictly ascending chain $\mathbb{N} \prec \mathcal{P}(\mathbb{N}) \prec \mathcal{P}(\mathcal{P}(\mathbb{N})) \prec \cdots$, showing there is no largest set.
* **Connection to $\mathbb{R}$ (Rudin p. 30):** Via binary expansions of real numbers, Rudin Theorem 2.14 implies that the set of real numbers $\mathbb{R}$ is uncountable.
* **Cardinal vs. ordinal exponentiation (Halmos §23):** Here $2^\omega$ denotes the set of all functions from $\omega$ into $2 = \{0, 1\}$, which is uncountable; in ordinal arithmetic, $2^\omega$ denotes ordinal exponentiation, which equals $\omega$ and is countable.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-cantor-power-set]]
:::
