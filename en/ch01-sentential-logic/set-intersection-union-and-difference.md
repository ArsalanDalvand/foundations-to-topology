---
uid: MK-BQKMSN
kind: concept
subtype: structure
slug: set-intersection-union-and-difference
status: canonical
schema_version: 2.0.0
lang: en
title_fa: اشتراک، اجتماع و تفاضل مجموعه‌ها
title_en: Set Intersection, Union, and Difference
aliases: []
slogan_fa: عملگرهای پایهٔ مجموعه‌ای متناظر با عطف، فصل و نقیض در منطق
slogan_en: Core set operations corresponding to logical conjunction, disjunction, and negation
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
- velleman-3e#Sec1.4:p35-39
authors:
- human:arsalan-dalvand
created: '2026-12-03T20:06:37Z'
updated: '2026-12-03T20:06:37Z'
rel_requires:
- truth-sets-and-elementhood-test
tags: []
---

:::abstract[Motivation and Intuition]
If $A$ is the truth set of $P(x)$ and $B$ is the truth set of $Q(x)$, what are the truth sets of $P(x) \land Q(x)$, $P(x) \lor Q(x)$, and $\neg P(x)$? Set intersection, union, and difference answer this question directly by lifting the logical connectives of [[basic-logical-connectives]] to operations on sets.
:::

---

## 1. Formal Definition

:::definition[Intersection, Union, and Difference of Sets]{#definition}
Let $A$ and $B$ be sets (Velleman, Definition 1.4.1).

1. **Intersection:** The :cloze[intersection]{hint="elements common to both A and B"} of $A$ and $B$ is
   $$
   A \cap B = \{x \mid x \in A \text{ and } x \in B\}.
   $$
2. **Union:** The :cloze[union]{hint="elements in A or B, or both"} of $A$ and $B$ (using inclusive "or") is
   $$
   A \cup B = \{x \mid x \in A \text{ or } x \in B\}.
   $$
3. **Difference:** The :cloze[difference]{hint="elements in A that are not in B"} of $A$ and $B$ is
   $$
   A \setminus B = \{x \mid x \in A \text{ and } x \notin B\}.
   $$
:::

When $A = \{x \mid P(x)\}$ and $B = \{x \mid Q(x)\}$ over a universe $U$, the truth sets of $P(x) \land Q(x)$, $P(x) \lor Q(x)$, and $\neg P(x)$ are $A \cap B$, $A \cup B$, and $U \setminus A$, respectively. See also [[venn-diagram-set-operations-lab]] to inspect each region visually.

---

## 2. Quick Litmus Test

1. **Membership expansion:** Translate $x \in A \cap B$ to $x \in A \land x \in B$, $x \in A \cup B$ to $x \in A \lor x \in B$, and $x \in A \setminus B$ to $x \in A \land \neg(x \in B)$.
2. **Inclusive union:** Remember that "or" in $A \cup B$ is always inclusive (see [[pitfall-exclusive-vs-inclusive-or]]); elements in both $A$ and $B$ belong to $A \cup B$.
3. **Type discipline:** Logical connectives ($\land, \lor, \neg$) combine **statements**; set operations ($\cap, \cup, \setminus$) combine **sets**.

---

## 3. Examples, Non-Examples, and Learner Challenge

* **Canonical examples (Velleman, Examples 1.4.2–1.4.3):**
  * For $A = \{1, 2, 3, 4, 5\}$ and $B = \{2, 4, 6, 8, 10\}$: $A \cap B = \{2, 4\}$, $A \cup B = \{1, 2, 3, 4, 5, 6, 8, 10\}$, and $A \setminus B = \{1, 3, 5\}$.
  * For $A = \{x \mid x \text{ is a man}\}$ and $B = \{x \mid x \text{ has brown hair}\}$: $A \setminus B = \{x \mid x \text{ is a man and } x \text{ does not have brown hair}\}$.
* **Non-examples (syntactic category errors):** Expressions such as $A \land B$ or $P(x) \cap Q(x)$ are completely meaningless and must never be written.

:::question[Learner-Generated Example]
Give two nonempty sets $A$ and $B$ such that $A \setminus B = A$ and $A \cap B = \emptyset$, and check your answer using the elementhood tests.
:::

| Set Operation | Elementhood Form | Corresponding Logical Connective |
| :--- | :--- | :--- |
| $A \cap B$ | $x \in A \land x \in B$ | Conjunction ($\land$) |
| $A \cup B$ | $x \in A \lor x \in B$ | Inclusive disjunction ($\lor$) |
| $A \setminus B$ | $x \in A \land \neg(x \in B)$ | Conjunction with negation ($\land, \neg$) |
