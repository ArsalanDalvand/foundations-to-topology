---
uid: MK-KZ1VFC
kind: remark
subtype: intuition
slug: rudin-countability-bridge
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۲.۱–۲.۱۴ — پل شمارایی رودین از فصل ششم به توپولوژی
title_en: 2.1–2.14 — Rudin Countability Bridge (2.1-2.14)
aliases: []
slogan_fa: اتصال مفاهیم شمارایی، اتحاد شمارای مجموعه‌های شمارا و ناشمارایی دنباله‌های دودویی به فضای متری
slogan_en: Bridging countability, countable unions, and uncountability of binary sequences into metric topology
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
  - rudin-pma-3e#Sec2.1-2.14:p24-30
authors:
  - human:arsalan-dalvand
created: '2026-12-03T23:03:30Z'
updated: '2026-12-03T23:03:30Z'
rel_requires:
  - equipotence-and-dominance
  - countable-sets-and-infinite-subsets
  - countable-union-and-countability-of-q
  - theorem-cantor-power-set
tags:
  - countability
  - bridge
  - rudin
  - cantor-diagonal
  - stage1-english
---

:::abstract[Purpose of This Bridge]
Rudin opens Basic Topology with a compact review of functions, cardinality, indexed families, and Cantor's diagonal argument (Rudin 2.1–2.14, pp. 24–30). Because those foundations are already developed in full rigor elsewhere in this knowledge base, this bridge maps Rudin's numbering directly to existing atoms without duplicating their proofs, while noting Rudin's specific terminology conventions.
:::

---

## 1. Cross-Reference Map for Rudin 2.1 through 2.14

| Rudin Reference | Topic in Rudin | Corresponding Atom | Key Convention or Note |
| :--- | :--- | :--- | :--- |
| 2.1–2.2 | Functions, images $f(E)$, inverse images $f^{-1}(E)$, 1-1, onto | [[equipotence-and-dominance]] | Rudin writes $f$ maps $A$ *into* $B$ for any function and *onto* $B$ for surjectivity |
| 2.3 | Equivalence $A \sim B$ (bijection) as an equivalence relation | [[equipotence-and-dominance]] | Reflexive, symmetric, and transitive |
| 2.4–2.6 | $J_n = \{1, \dots, n\}$, $J = \mathbb{N}$; finite, infinite, countable, uncountable, at most countable; $\mathbb{Z} \sim J$ | [[finite-sets-and-pigeonhole]], [[countable-sets-and-infinite-subsets]] | Rudin uses **countable** to mean countably infinite ($A \sim J$) |
| 2.7 | Sequences $\{x_n\}$ as functions defined on $J$ | [[countable-sets-and-infinite-subsets]] | Terms need not be distinct; countable sets can be arranged in a sequence |
| 2.8 | Every infinite subset of a countable set is countable | [[countable-sets-and-infinite-subsets]] | Countable sets represent the smallest infinity |
| 2.9–2.11 | Indexed unions $\bigcup_\alpha E_\alpha$, intersections $\bigcap_\alpha E_\alpha$, algebraic laws | [[countable-union-and-countability-of-q]] | Commutative, associative, and distributive laws for sets |
| 2.12 and Corollary | Countable union of countable sets is countable; at most countable variant | [[countable-union-and-countability-of-q]] | Proved via diagonal enumeration of the infinite array $\{x_{n,k}\}$ |
| 2.13 and Corollary | Set $B_n$ of $n$-tuples over countable $A$ is countable; $\mathbb{Q}$ is countable | [[countable-union-and-countability-of-q]] | Proved by induction on $n$ using 2.12 |
| 2.14 | Set $A$ of all binary sequences $\{0, 1\}^{\mathbb{N}}$ is uncountable | [[theorem-cantor-power-set]] | Cantor's diagonal process; previews [[theorem-uncountability-of-perfect-sets]] |

---

## 2. Terminology and Notation Alerts for Metric Topology

:::remark[Rudin Terminology and Bergman Clarifications]{foldable}
Three small notational habits in Rudin 2.1–2.14 reappear throughout metric topology:

1. **Countable vs. at most countable (Rudin 2.4):** In Rudin, *countable* strictly means bijective with $J = \{1, 2, 3, \dots\}$ (countably infinite). Finite sets are excluded unless Rudin writes *at most countable*.
2. **Sequence notation (Supplementary note, Bergman):** Rudin denotes a sequence by $\{x_n\}$, even though braces also denote sets. Bergman recommends keeping in mind that $\{x_n\}$ is an ordered function $(x_n)_{n \in J}$, not merely its unordered range.
3. **Why 2.14 appears here:** Rudin uses Cantor's diagonal argument in Theorem 2.14 to establish uncountability of binary sequences, and later gives a purely topological proof of the uncountability of $\mathbb{R}$ via nonempty perfect sets in [[theorem-uncountability-of-perfect-sets]] (Rudin 2.43).
:::

:::tip[Exercises Solvable Up to This Point]
Right after mastering Rudin Sections `2.1–2.14` (countability, algebraic numbers, and diagonalization), you have every prerequisite needed to solve Exercises 1–4 cleanly: [[rudin-ch2-ex-01]], [[rudin-ch2-ex-02]], [[rudin-ch2-ex-03]], and [[rudin-ch2-ex-04]].
:::
