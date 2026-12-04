---
uid: MK-SPN07W
kind: concept
subtype: structure
slug: symmetric-difference
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تفاضل متقارن
title_en: Symmetric Difference
aliases: []
slogan_fa: مجموعهٔ عضوهایی که دقیقاً در یکی از دو مجموعه حضور دارند
slogan_en: The set of elements belonging to either A or B, but not both
msc_primary: '03E02'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
- velleman-3e#Sec1.4:p36-41
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
- set-intersection-union-and-difference
tags: []
---

:::abstract[Motivation and Intuition]
While set union $A \cup B$ corresponds to inclusive "or," mathematics often needs the set of elements that belong to **either $A$ or $B$, but not both**. The symmetric difference $A \triangle B$ captures this exact exclusive region and admits two algebraically distinct—yet always equal—formulas.
:::

---

## 1. Formal Definition

:::definition[Symmetric Difference]{#definition}
Let $A$ and $B$ be sets (Velleman, §1.4, pp. 37–38). The :cloze[symmetric difference]{hint="elements in A or B but not both"} of $A$ and $B$, denoted $A \triangle B$, is the set of objects that are elements of either $A$ or $B$, but not both:

$$
A \triangle B = (A \setminus B) \cup (B \setminus A) = (A \cup B) \setminus (A \cap B).
$$
:::

These two descriptions are always equal because, writing $P$ for $x \in A$ and $Q$ for $x \in B$, their logical forms $(P \land \neg Q) \lor (Q \land \neg P)$ and $(P \lor Q) \land \neg(P \land Q)$ have identical truth tables (Velleman, Figure 1.13; see [[logical-equivalence]]).

| $P$ ($x \in A$) | $Q$ ($x \in B$) | $(P \lor Q) \land \neg(P \land Q)$ | $(P \land \neg Q) \lor (Q \land \neg P)$ |
| :--- | :--- | :--- | :--- |
| F | F | F | F |
| F | T | T | T |
| T | F | T | T |
| T | T | F | F |

---

## 2. Quick Litmus Test

1. **Membership test:** An element $x$ lies in $A \triangle B$ iff $x$ belongs to **exactly one** of $A$ and $B$.
2. **Overlap exclusion:** Every element of $A \cap B$ is excluded from $A \triangle B$; if $A$ and $B$ are disjoint, then $A \triangle B = A \cup B$.
3. **Symmetry check:** Unlike set difference $A \setminus B$, symmetric difference is symmetric: $A \triangle B = B \triangle A$.

---

## 3. Examples, Non-Examples, and Learner Challenge

* **Canonical example (Velleman, Example 1.4.2):** Let $A = \{1, 2, 3, 4, 5\}$ and $B = \{2, 4, 6, 8, 10\}$. Then $A \cup B = \{1, 2, 3, 4, 5, 6, 8, 10\}$ and $A \cap B = \{2, 4\}$, so $(A \cup B) \setminus (A \cap B) = \{1, 3, 5, 6, 8, 10\}$. Likewise, $A \setminus B = \{1, 3, 5\}$ and $B \setminus A = \{6, 8, 10\}$, giving the exact same union $(A \setminus B) \cup (B \setminus A) = \{1, 3, 5, 6, 8, 10\}$.
* **Non-example (confusing with $A \setminus B$):** For the same sets, $6 \in A \triangle B$ because $6 \in B \setminus A$, whereas $6 \notin A \setminus B$. Compare both regions in [[venn-diagram-set-operations-lab]].

:::question[Learner-Generated Example]
Find two nonempty sets $A$ and $B$ such that $A \triangle B = \emptyset$, and explain what condition forces $A \triangle B$ to be empty.
:::

| Property | Set Difference $A \setminus B$ | Symmetric Difference $A \triangle B$ |
| :--- | :--- | :--- |
| Order sensitivity | Not symmetric ($A \setminus B \neq B \setminus A$ in general) | Symmetric ($A \triangle B = B \triangle A$) |
| Elements in $B$ only | Excluded | Included |
| Elements in $A \cap B$ | Excluded | Excluded |
