---
uid: MK-MVTF1V
kind: concept
subtype: role_concept
slug: subset-and-set-equality
status: canonical
schema_version: 2.0.0
lang: en
title_fa: زیرمجموعه و برابری مجموعه‌ها
title_en: Subset and Set Equality
aliases: []
slogan_fa: 'تعریف سوری زیرمجموعه، نقیض آن و معادل‌سازی برابری مجموعه‌ها با شمول دوطرفه'
slogan_en: 'Quantified definitions of subset, non-subset, vacuous inclusion, and mutual-inclusion set equality'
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
  - velleman-3e#Sec2.1:p61
  - velleman-3e#Sec2.2:p68-69,73-75
  - velleman-3e#Sec2.3:p78-79
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - universal-quantifier
  - truth-sets-and-elementhood-test
tags:
  - quantificational-logic
  - set-theory
  - subset
  - stage1-english
---

:::abstract[Motivation and Intuition]
Quantifiers let us express set inclusion, non-inclusion, and set equality as exact logical formulas. Translating $A \subseteq B$ and $A = B$ into quantified statements turns set-theoretic claims into routine logical analysis via [[universal-quantifier]] and [[truth-sets-and-elementhood-test]].
:::

---

## 1. Formal Definitions

:::definition[Subset and Set Equality]{#definition}
Let $A$ and $B$ be sets (Velleman, §2.1 Example 2.1.2, p. 61; §2.2, pp. 73–75).

1. **Subset ($A \subseteq B$):** $A$ is a :cloze[subset]{hint="every element of A belongs to B"} of $B$, written $A \subseteq B$, when every element of $A$ is an element of $B$:
   $$
   A \subseteq B \iff \forall x (x \in A \to x \in B) \iff \forall x \in A (x \in B).
   $$
2. **Set Equality ($A = B$):** Two sets are equal when they have exactly the same elements:
   $$
   A = B \iff \forall x (x \in A \leftrightarrow x \in B) \iff (A \subseteq B \land B \subseteq A).
   $$
:::

The second equivalence for $A = B$ follows by rewriting the biconditional as two conditionals and applying [[quantifier-distribution-laws]] to distribute $\forall x$ over $\land$ (Velleman, §2.2, p. 75).

---

## 2. Negation and Vacuous Inclusion

* **Non-subset ($A \not\subseteq B$):** Applying [[quantifier-negation-laws]], [[conditional-laws]], and De Morgan's law (Velleman, §2.2 Example 2.2.1, pp. 68–69) yields
  $$
  A \not\subseteq B \iff \neg \forall x (x \in A \to x \in B) \iff \exists x (x \in A \land x \notin B).
  $$
* **Empty set is a subset of every set:** Rewriting $\emptyset \subseteq B$ as $\forall x \in \emptyset (x \in B)$ makes the statement vacuously true for every set $B$, because no $x$ satisfies $x \in \emptyset$ (Velleman, §2.2, p. 74).

---

## 3. Worked Textbook Analyses

* **Compound inclusion (Velleman, §2.1 Example 2.1.2(6), p. 61):** Expanding $A \cap B \subseteq B \setminus C$ gives $\forall x [(x \in A \land x \in B) \to (x \in B \land x \notin C)]$.
* **Indexed inclusion (Velleman, §2.3 Example 2.3.1(2), p. 79):** The statement $\{x_i \mid i \in I\} \subseteq A$ translates to $\forall x (\exists i \in I (x = x_i) \to x \in A)$, or more concisely $\forall i \in I (x_i \in A)$.

:::question[Learner-Generated Example]
Give two finite sets $A$ and $B$ such that $A \subseteq B$ is false, and name a specific witness $x$ confirming $\exists x (x \in A \land x \notin B)$.
:::

| Statement | Quantified Form | Negation (Positive Form) |
| :--- | :--- | :--- |
| $A \subseteq B$ | $\forall x (x \in A \to x \in B)$ | $\exists x (x \in A \land x \notin B)$ |
| $A = B$ | $\forall x (x \in A \leftrightarrow x \in B)$ | $\exists x [(x \in A \land x \notin B) \lor (x \in B \land x \notin A)]$ |
