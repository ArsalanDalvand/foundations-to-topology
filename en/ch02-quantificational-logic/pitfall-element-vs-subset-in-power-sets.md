---
uid: MK-HDFJ2W
kind: pitfall
subtype: misconception
slug: pitfall-element-vs-subset-in-power-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تفاوت عضو بودن و زیرمجموعه بودن در مجموعهٔ توانی
title_en: Element vs. Subset in Power Sets
aliases: []
slogan_fa: 'چرا عضو یک مجموعه، عضو خانواده یا مجموعهٔ توانی آن نیست و چرا تهی با مجموعهٔ تک‌عضوی تهی تفاوت دارد'
slogan_en: 'Why elements of a set are not elements of its family or power set, and why the empty set differs from its singleton'
msc_primary: '03E02'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: evaluate
bloom_knowledge: conceptual
dok: 3
sources:
  - velleman-3e#Sec2.3:p79-81
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - power-set
  - subset-and-set-equality
tags:
  - quantificational-logic
  - pitfall
  - power-set
  - stage1-english
---

:::pitfall[Misconception - Treating Elementhood and Subset as Interchangeable in Power Sets]{#pitfall}
* **Common Mistake:** Writing $7 \in \mathcal{P}(\{7, 12\})$, assuming membership is transitive ($1 \in A$ and $A \in \mathcal{F}$ implies $1 \in \mathcal{F}$), or equating $\emptyset$ with $\{\emptyset\}$.
* **Root Cause:** Collapsing set levels instead of tracking whether an object is an element of $A$, a subset of $A$ (hence an element of $\mathcal{P}(A)$), or a family of subsets of $A$ (hence a subset of $\mathcal{P}(A)$).
:::

---

## 1. Velleman's Concrete Witnesses (pp. 79–80)

* **Membership is not transitive (p. 79):** Let $A = \{1, 2, 3\}$, $B = \{4\}$, $C = \emptyset$, and $\mathcal{F} = \{A, B, C\} = \{\{1, 2, 3\}, \{4\}, \emptyset\}$. Here $1 \in A$ and $A \in \mathcal{F}$, yet $1 \notin \mathcal{F}$: $\mathcal{F}$ has only three elements, all of which are sets, not numbers.
* **Courses vs. sets of courses (p. 80):** If Tina's course set is $C_t = \{\text{Calculus}, \text{English Composition}, \text{American History}\}$ and $\mathcal{F} = \{C_s \mid s \in S\}$, then $C_t \in \mathcal{F}$ and $\text{Calculus} \in C_t$, yet $\text{Calculus} \notin \mathcal{F}$.
* **Power set of a two-element set (p. 80):** For $A = \{7, 12\}$, $\mathcal{P}(A) = \{\emptyset, \{7\}, \{12\}, \{7, 12\}\}$. Thus $7 \in A$ gives $\{7\} \subseteq A$ and $\{7\} \in \mathcal{P}(A)$, whereas $7 \notin \mathcal{P}(A)$ and $\{7\} \not\subseteq \mathcal{P}(A)$.
* **Empty set vs. its power set (p. 80):** $\mathcal{P}(\emptyset) = \{\emptyset\} \neq \emptyset$. While $\emptyset$ has $0$ elements, $\{\emptyset\}$ has $1$ element (namely $\emptyset$).

---

## 2. Level-Tracking Prevention Checklist

1. **Unpack $\mathcal{P}(A)$ first:** Always replace $X \in \mathcal{P}(A)$ with $X \subseteq A$ (see [[power-set]] and [[subset-and-set-equality]]).
2. **Distinguish one subset from a family of subsets:** Each student's course set satisfies $C_s \subseteq C$, hence $C_s \in \mathcal{P}(C)$; collecting all of them yields $\mathcal{F} = \{C_s \mid s \in S\} \subseteq \mathcal{P}(C)$, not $\mathcal{F} \in \mathcal{P}(C)$ (Velleman, p. 80).

| Statement for $A = \{7, 12\}$ | Truth Value | Reason |
| :--- | :---: | :--- |
| $\{7\} \in \mathcal{P}(A)$ | True | $\{7\} \subseteq A$ |
| $7 \in \mathcal{P}(A)$ | False | $7$ is not a subset of $A$ |
| $\{\{7\}\} \subseteq \mathcal{P}(A)$ | True | Its only element $\{7\}$ is in $\mathcal{P}(A)$ |
| $\emptyset \in \mathcal{P}(\emptyset)$ | True | $\emptyset \subseteq \emptyset$, so $\mathcal{P}(\emptyset) = \{\emptyset\}$ |

:::quick-check[True or False: For $A = \{7, 12\}$, we have $\{7\} \subseteq \mathcal{P}(A)$ because $7 \in A$.]{answer="false"}
False. Since $7 \in A$, we have $\{7\} \subseteq A$, which means $\{7\} \in \mathcal{P}(A)$ and $\{\{7\}\} \subseteq \mathcal{P}(A)$—not $\{7\} \subseteq \mathcal{P}(A)$, because $7$ itself is not a subset of $A$.
:::
