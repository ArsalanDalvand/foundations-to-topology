---
uid: MK-PJQ2T7
kind: assertion
subtype: theorem
slug: theorem-set-difference-contradiction
status: canonical
schema_version: 2.0.0
lang: en
title_fa: قضیه تفاضل مجموعه‌ها با برهان خلف
title_en: Set Difference Contradiction Theorem
aliases: []
slogan_fa: نتیجه‌گیری عضویت در تفاضل مجموعه‌ها از شمول تفاضل
slogan_en: Set difference membership theorem proven by contradiction
msc_primary: '03E02'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
- velleman-3e#Sec3.2:p106-107
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:37:01Z'
updated: '2026-12-03T20:37:01Z'
rel_depends_sig:
- set-intersection-union-and-difference
- subset-and-set-equality
rel_requires:
- strategy-reexpressing-negations-and-contradiction
tags:
- proof-strategies
- contradiction
- set-difference
- stage1-english
---

:::abstract[Core Idea and Intuition]
When a direct proof stalls on an atomic goal such as $x \in B$, assuming the negation $x \notin B$ and unpacking the definitions of the givens can expose a hidden contradiction. This benchmark theorem (Velleman §3.2, Example 3.2.3, pp. 106–107) demonstrates how [[set-intersection-union-and-difference]] and [[subset-and-set-equality]] interact under [[strategy-reexpressing-negations-and-contradiction]].
:::

---

## 1. Formal Statement

:::theorem[Set Difference Contradiction Theorem]{#statement}
Suppose :hyp[$A, B$, and $C$ are sets]{#H1} and :hyp[$A \setminus B \subseteq C$]{#H2}, and $x$ is anything at all. Then :goal[if $x \in A \setminus C$ then $x \in B$]{#G}:

$$
x \in A \setminus C \to x \in B.
$$
:::

Because $x$ is completely unspecified, this pointwise implication is the exact engine behind the universal inclusion $A \setminus C \subseteq B$ developed via [[strategy-proving-universal-goals]].

---

## 2. Converse and Boundary Analysis

* **Converse status:** The converse implication $x \in B \to x \in A \setminus C$ is **false** in general.
* **Counterexample to the converse:** Let $A = \{1\}$, $B = \{1, 2\}$, and $C = \{1\}$. Then $A \setminus B = \emptyset \subseteq C$, so `#H1` and `#H2` both hold. For $x = 2$, we have $x \in B$, yet $x \notin A \setminus C$ because $A \setminus C = \emptyset$.
* **Necessity of hypothesis `#H2`:** If $A \setminus B \subseteq C$ is dropped, the theorem fails. Take $A = \{1\}$, $B = \emptyset$, $C = \emptyset$, and $x = 1$: then $x \in A \setminus C = \{1\}$, while $x \notin B$.

---

## 3. Formal Proof

The complete scratch-work analysis and step-by-step contradiction argument are given in [[proof-set-difference-contradiction]].

:::proof[Complete Formal Proof]{foldable}
![[proof-set-difference-contradiction]]
:::
