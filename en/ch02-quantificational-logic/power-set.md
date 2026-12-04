---
uid: MK-HEW71Y
kind: concept
subtype: structure
slug: power-set
status: canonical
schema_version: 2.0.0
lang: en
title_fa: مجموعهٔ توانی
title_en: Power Set
aliases: []
slogan_fa: 'مجموعهٔ تمام زیرمجموعه‌های یک مجموعه و قاعدهٔ باز کردن نماد بیرونی‌تر'
slogan_en: 'The family of all subsets of a set and the outermost-symbol expansion rule'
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
  - velleman-3e#Sec2.3:p80-81
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - subset-and-set-equality
tags:
  - quantificational-logic
  - set-theory
  - power-set
  - stage1-english
---

:::abstract[Motivation and Intuition]
Anything can be an element of a set, including other sets. Collecting every subset of a given set $A$ into a single family produces its power set $\mathcal{P}(A)$, turning subset relations $x \subseteq A$ from [[subset-and-set-equality]] into elementhood statements $x \in \mathcal{P}(A)$.
:::

---

## 1. Formal Definition

:::definition[Power Set]{#definition}
Suppose $A$ is a set (Velleman, §2.3 Definition 2.3.2, p. 80). The :cloze[power set]{hint="set whose elements are all subsets of A"} of $A$, denoted $\mathcal{P}(A)$, is the set whose elements are all the subsets of $A$:
$$
\mathcal{P}(A) = \{x \mid x \subseteq A\}.
$$
:::

By the elementhood test (Velleman, §2.3 Example 2.3.3(1), p. 80), saying $x \in \mathcal{P}(A)$ means precisely $x \subseteq A$, which expands to $\forall y (y \in x \to y \in A)$.

---

## 2. Outermost-Symbol Expansion Rule

When expanding compound power-set expressions, Velleman recommends always unpacking the **outermost** symbol first (§2.3, p. 81):

1. **$x \in \mathcal{P}(A \cap B)$ (Example 2.3.3(4), p. 81):** Power set is outermost, giving $\forall y (y \in x \to y \in A \cap B)$, then $\forall y [y \in x \to (y \in A \land y \in B)]$.
2. **$x \in \mathcal{P}(A) \cap \mathcal{P}(B)$ (Example 2.3.3(5), p. 81):** Intersection is outermost, giving $(x \in \mathcal{P}(A)) \land (x \in \mathcal{P}(B))$, then $\forall y (y \in x \to y \in A) \land \forall y (y \in x \to y \in B)$.
3. **$\mathcal{P}(A) \subseteq \mathcal{P}(B)$ (Example 2.3.3(2), p. 80):** Subset is outermost, giving $\forall x [\forall y (y \in x \to y \in A) \to \forall y (y \in x \to y \in B)]$.

Velleman notes (p. 81) that the expansions of $x \in \mathcal{P}(A \cap B)$ and $x \in \mathcal{P}(A) \cap \mathcal{P}(B)$ are logically equivalent, so $\mathcal{P}(A \cap B) = \mathcal{P}(A) \cap \mathcal{P}(B)$ holds for all sets $A$ and $B$ (whereas replacing $\cap$ by $\cup$ fails in general).

---

## 3. Canonical Examples and Pitfall Link

* **Two-element set (Velleman, p. 80):** For $A = \{7, 12\}$, the four subsets are $\emptyset$, $\{7\}$, $\{12\}$, and $\{7, 12\}$, so $\mathcal{P}(A) = \{\emptyset, \{7\}, \{12\}, \{7, 12\}\}$.
* **Empty set (Velleman, p. 80):** Although $\emptyset$ has no elements, it has one subset ($\emptyset$ itself), so $\mathcal{P}(\emptyset) = \{\emptyset\} \neq \emptyset$.
* **Family of subsets (Velleman, p. 80):** If $C$ is the set of all courses and $C_s \subseteq C$ is the set of courses taken by student $s \in S$, then $C_s \in \mathcal{P}(C)$ for each $s$, so $\mathcal{F} = \{C_s \mid s \in S\} \subseteq \mathcal{P}(C)$. See [[pitfall-element-vs-subset-in-power-sets]] for the boundary between $\in$ and $\subseteq$.

:::question[Learner-Generated Example]
Pick a one-element set $A = \{a\}$, list all elements of $\mathcal{P}(A)$, and verify which of $a \in \mathcal{P}(A)$ and $\{a\} \in \mathcal{P}(A)$ is true.
:::
