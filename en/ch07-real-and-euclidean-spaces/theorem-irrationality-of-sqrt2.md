---
uid: MK-E1XF3Q
kind: assertion
subtype: theorem
slug: theorem-irrationality-of-sqrt2
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۱–۱.۲ — قضیهٔ گنگ بودن جذر دو و فقدان کران گویا
title_en: 1.1–1.2 — Irrationality of sqrt(2) and Gaps in the Rationals
aliases:
  - Irrationality of the Square Root of Two
  - Rudin Example 1.1
slogan_fa: هیچ عدد گویایی با مربع برابر دو وجود ندارد و مجموعه‌های متناظر در گویاها فاقد ماکزیمم و مینیمم‌اند
slogan_en: 'No rational number satisfies $p^2 = 2$, exposing order gaps in $\mathbb{Q}$.'
msc_primary: '26A03'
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
  - rudin-pma-3e#Sec1.1-1.2:p1-2
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - strategy-reexpressing-negations-and-contradiction
tags:
  - irrationality
  - rational-numbers
  - order-gaps
  - rudin
  - stage1-english
---

:::abstract[Core Message and Intuition]
Analysis requires a number system in which convergent sequences have well-defined limits. Rudin opens his treatment of the real numbers by showing that the rational number system $\mathbb{Q}$ is inadequate both algebraically and order-theoretically: no rational $p$ satisfies $p^2 = 2$, and the rational numbers split around $\sqrt{2}$ into a gap with no largest lower rational and no smallest upper rational.
:::

---

## 1. Formal Statement (Rudin Example 1.1)

Throughout this study of the number systems, $\mathbb{Q}$ denotes the set of all rational numbers, that is, numbers of the form $m/n$ where $m$ and $n$ are integers and $n \neq 0$ (Rudin Definition 1.4, p. 3).

:::theorem[Irrationality of the Square Root of Two and Rational Order Gaps]{#statement}
Let :hyp[$\mathbb{Q}$ be the set of rational numbers with its usual arithmetic and order]{#H1}, and let :hyp[$A = \{p \in \mathbb{Q} \mid p > 0 \text{ and } p^2 < 2\}$ and $B = \{p \in \mathbb{Q} \mid p > 0 \text{ and } p^2 > 2\}$]{#H2}. Then :goal[the equation $p^2 = 2$ is not satisfied by any rational $p \in \mathbb{Q}$, the set $A$ contains no largest number, and the set $B$ contains no smallest number]{#G} (Rudin Example 1.1, p. 2).
:::

More explicitly, the second conclusion asserts that for every $p \in A$ there exists a rational $q \in A$ with $p < q$, and for every $p \in B$ there exists a rational $q \in B$ with $q < p$.

---

## 2. Order Gaps in the Rationals (Rudin Remark 1.2)

The sets $A$ and $B$ partition all positive rational numbers into two nonempty pieces with every element of $A$ strictly smaller than every element of $B$.

* **Order density does not prevent gaps:** Between any two distinct rationals $r < s$, their midpoint $(r + s)/2$ is rational and satisfies $r < (r + s)/2 < s$. Yet $\mathbb{Q}$ still contains order gaps such as the cut $(A, B)$ at $\sqrt{2}$.
* **Structural diagnosis:** In the language of [[ordered-set-and-least-upper-bound-property]], $A$ is nonempty and bounded above in $\mathbb{Q}$ (every member of $B$ is an upper bound), yet $A$ has no least upper bound in $\mathbb{Q}$.
* **Why $\mathbb{R}$ is needed:** As Rudin emphasizes in Remark 1.2 (p. 2), the real number system fills these gaps (see [[real-field-existence-theorem]]), which is the primary reason $\mathbb{R}$ plays its foundational role in analysis.

---

## 3. Formal Proof

:::proof[Complete Formal Proof]{foldable}
![[proof-irrationality-of-sqrt2]]
:::
