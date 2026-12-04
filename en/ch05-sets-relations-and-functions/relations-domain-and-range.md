---
uid: MK-HWM09Y
kind: concept
subtype: structure
slug: relations-domain-and-range
status: canonical
schema_version: 2.0.0
lang: en
title_fa: روابط، دامنه و برد
title_en: Relations, Domain, and Range
aliases: []
slogan_fa: رابطه به‌عنوان زیرمجموعه‌ای از ضرب دکارتی همراه با دامنه و برد آن
slogan_en: Relations as sets of ordered pairs with their domain and range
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
  - halmos-nst#Sec7
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - kuratowski-ordered-pair-and-cartesian-product
tags:
  - set-theory
  - relations
  - domain
  - range
  - stage1-english
---

:::abstract[Motivation and Intuition]
Everyday binary relations—such as marriage between people or belonging between elements and sets—uniquely determine the collection of ordered pairs $(x, y)$ for which $x$ stands in that relation to $y$. Following Halmos (§7), set theory turns this heuristic into a definition by identifying each binary relation directly with its set of ordered pairs (see [[kuratowski-ordered-pair-and-cartesian-product]]).
:::

---

## 1. Formal Definitions

:::definition[Binary Relation, Domain, and Range]{#definition}
A :cloze[relation]{hint="set each of whose elements is an ordered pair"} (explicitly, a *binary* relation) is a set $R$ of ordered pairs: if $z \in R$, then there exist $x$ and $y$ such that $z = (x, y)$. We often write $xRy$ for $(x, y) \in R$.

The :cloze[domain]{hint="projection of R onto the first coordinate"} and :cloze[range]{hint="projection of R onto the second coordinate"} of $R$, denoted $\operatorname{dom} R$ and $\operatorname{ran} R$, are the projections of $R$ onto its first and second coordinates:

$$
\begin{aligned}
\operatorname{dom} R &= \{x : \text{for some } y\,(xRy)\}, \\
\operatorname{ran} R &= \{y : \text{for some } x\,(xRy)\}.
\end{aligned}
$$
:::

When $R \subseteq X \times Y$ (so $\operatorname{dom} R \subseteq X$ and $\operatorname{ran} R \subseteq Y$), Halmos (§7) calls $R$ a relation *from* $X$ *to* $Y$; when $Y = X$, we call $R$ a relation *in* $X$.

---

## 2. Reflexivity, Symmetry, and Transitivity

For a relation $R$ in a set $X$, Halmos (§7) singles out three structural properties:

1. **Reflexive:** $xRx$ for every $x \in X$.
2. **Symmetric:** $xRy$ implies $yRx$ (for all $x, y \in X$).
3. **Transitive:** $xRy$ and $yRz$ imply $xRz$ (for all $x, y, z \in X$).

A relation in $X$ that satisfies all three properties is an *equivalence relation* (developed in [[equivalence-relations-and-partitions]]). The smallest equivalence relation in $X$ is equality in $X$, and the largest is $X \times X$.

---

## 3. Canonical Examples from Halmos

* **Empty relation:** $\emptyset$ is vacuously a set of ordered pairs (it has no element that fails to be an ordered pair), with $\operatorname{dom} \emptyset = \operatorname{ran} \emptyset = \emptyset$.
* **Cartesian product:** For non-empty sets $X$ and $Y$, $R = X \times Y$ is a relation from $X$ to $Y$ with $\operatorname{dom} R = X$ and $\operatorname{ran} R = Y$.
* **Equality in $X$:** $R = \{(x, y) \in X \times X : x = y\}$ has $\operatorname{dom} R = \operatorname{ran} R = X$; here $xRy$ means $x = y$.
* **Belonging from $X$ to $\mathcal{P}(X)$:** $R = \{(x, A) \in X \times \mathcal{P}(X) : x \in A\}$ has $\operatorname{dom} R = X$ and $\operatorname{ran} R = \mathcal{P}(X) \setminus \{\emptyset\}$ (since $\emptyset$ has no elements).

:::question[Learner-Generated Example]
Let $X = \{0, 1\}$. Write down a relation $R$ in $X$ that is strictly larger than the equality relation in $X$ and strictly smaller than $X \times X$, and determine $\operatorname{dom} R$ and $\operatorname{ran} R$.
:::
