---
uid: MK-FWM9BH
kind: concept
subtype: structure
slug: indexed-families-of-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: خانواده‌های اندیس‌دار مجموعه‌ها
title_en: Indexed Families of Sets
aliases: []
slogan_fa: 'برچسب‌گذاری اعضای یک خانواده با مجموعهٔ اندیس و نمادگذاری اشتراک و اجتماع اندیس‌دار'
slogan_en: 'Labeling sets by an index set and writing indexed intersections and unions'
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
  - velleman-3e#Sec2.3:p78-80,84-86
authors:
  - human:arsalan-dalvand
created: '2026-12-03T20:26:09Z'
updated: '2026-12-03T20:26:09Z'
rel_requires:
  - union-and-intersection-of-a-family
tags:
  - quantificational-logic
  - set-theory
  - indexed-family
  - stage1-english
---

:::abstract[Motivation and Intuition]
Instead of testing every candidate object with a predicate $\{x \mid P(x)\}$, we often generate a set or family by varying a label $i$ across an **index set** $I$. Indexed families provide the standard $\bigcap_{i \in I} A_i$ and $\bigcup_{i \in I} A_i$ notation used throughout analysis and topology, building directly on [[union-and-intersection-of-a-family]].
:::

---

## 1. Formal Definition

:::definition[Indexed Family and Indexed Operations]{#definition}
Let $I$ be a set, called the :cloze[index set]{hint="set of labels i indexing the elements or sets"} (Velleman, §2.3, pp. 78, 84).

1. **Indexed family of objects:** Given an object $x_i$ for each $i \in I$, the indexed family $A = \{x_i \mid i \in I\}$ is defined by
   $$
   \begin{aligned}
   A &= \{x \mid \exists i \in I (x = x_i)\}, \\
   x \in \{x_i \mid i \in I\} &\iff \exists i \in I (x = x_i).
   \end{aligned}
   $$
2. **Indexed union and intersection of sets:** For an indexed family of sets $\mathcal{F} = \{A_i \mid i \in I\}$,
   $$
   \bigcap_{i \in I} A_i = \bigcap \mathcal{F} = \{x \mid \forall i \in I (x \in A_i)\} \quad (I \neq \emptyset),
   $$
   $$
   \bigcup_{i \in I} A_i = \bigcup \mathcal{F} = \{x \mid \exists i \in I (x \in A_i)\}.
   $$
:::

Indices need not be numbers: Velleman (§2.3, pp. 78–80) indexes mothers $M = \{m_s \mid s \in S\}$ and course sets $\mathcal{F} = \{C_s \mid s \in S\}$ by the set $S$ of all students.

---

## 2. Quick Litmus Test

1. **Replacement form:** Expressions like $\{n^2 \mid n \in \mathbb{N}_0\}$ mean $\{x \mid \exists n \in \mathbb{N}_0 (x = n^2)\}$ (note that Velleman's $\mathbb{N}$ includes $0$, denoted $\mathbb{N}_0$ under our standing convention in [[theory-foundations-to-topology]]).
2. **Distinct index variables:** To say $\{n^2 \mid n \in \mathbb{N}_0\}$ and $\{n^3 \mid n \in \mathbb{N}_0\}$ are not disjoint, write $\exists n \in \mathbb{N}_0 \exists m \in \mathbb{N}_0 (n^2 = m^3)$ with two variables — witness $64 = 8^2 = 4^3$ (Velleman, Example 2.3.1(3), p. 79).
3. **Quantifier-operation order:** Check whether set difference sits inside or outside $\bigcup_{i \in I}$.

---

## 3. Worked Textbook Examples

* **Numeric indexed family (Velleman, §2.3 Example 2.3.7, p. 84):** Let $I = \{1, 2, 3\}$ and $A_i = \{i, i+1, i+2, i+3\}$. Listing $A_1 = \{1, 2, 3, 4\}$, $A_2 = \{2, 3, 4, 5\}$, and $A_3 = \{3, 4, 5, 6\}$ gives $\bigcap_{i \in I} A_i = \{3, 4\}$ and $\bigcup_{i \in I} A_i = \{1, 2, 3, 4, 5, 6\}$.
* **Order sensitivity (Velleman, §2.3 Example 2.3.8(3)–(6), p. 85):** With $L_s$ (students liked by $s$) and $A_s$ (students admired by $s$) over $S$:
  * $\bigcup_{s \in S} L_s \setminus \bigcup_{s \in S} A_s$ contains students liked by someone and admired by **nobody**, whereas $\bigcup_{s \in S} (L_s \setminus A_s)$ contains students liked by some $s$ who does not admire them (others may still admire them).
  * By contrast, $(\bigcap_{s \in S} L_s) \cap (\bigcap_{s \in S} A_s) = \bigcap_{s \in S} (L_s \cap A_s)$ via distribution of $\forall$ over $\land$.

:::question[Learner-Generated Example]
Let $I = \{1, 2\}$ and define two small sets $A_1, A_2$ so that $\bigcap_{i \in I} A_i = \{0\}$ and $\bigcup_{i \in I} A_i = \{-1, 0, 1\}$.
:::
