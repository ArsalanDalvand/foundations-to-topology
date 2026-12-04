---
uid: MK-CSPM73
kind: concept
subtype: structure
slug: bounds-supremum-and-well-ordered-sets
status: canonical
schema_version: 2.0.0
lang: en
title_fa: کران‌ها، سوپریمم و مجموعه‌های خوش‌ترتیب
title_en: Bounds, Supremum, and Well-Ordered Sets
aliases: []
slogan_fa: کران بالا و پایین، کوچک‌ترین کران بالا، عضو ماکزیمال و شرط خوش‌ترتیبی
slogan_en: Upper and lower bounds, least upper bound, maximal elements, and well-ordering
msc_primary: '06A06'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
sources:
  - halmos-nst#Sec14
  - halmos-nst#Sec22
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - partial-and-total-orders
  - well-ordering-principle
tags:
  - set-theory
  - bounds
  - supremum
  - infimum
  - well-ordered-set
  - halmos
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
In a general partially ordered set, extreme elements split into two distinct notions—least versus minimal—and subsets may have bounds without containing a smallest or largest element. Halmos (§14) formalizes initial segments, bounds, infimum, and supremum, laying the foundation for well-ordered sets and completeness in analysis.
:::

---

## 1. Initial Segments, Extreme Elements, and Bounds

Let $(X, \le)$ be a partially ordered set (see [[partial-and-total-orders]]). For any $a \in X$, Halmos (§14) defines the **strict initial segment** $s(a) = \{x \in X : x < a\}$ and the **weak initial segment** $\bar{s}(a) = \{x \in X : x \le a\}$.

:::definition[Extreme Elements, Bounds, Infimum, Supremum, and Well-Ordering (Halmos Section 14)]{#definition}
Let $(X, \le)$ be a partially ordered set and $E \subseteq X$.

1. **Least and greatest elements:** An element $a \in X$ is the :cloze[least element]{hint="smallest or first element"} of $X$ if $a \le x$ for all $x \in X$, and the **greatest element** if $x \le a$ for all $x \in X$. By antisymmetry, each is unique if it exists.
2. **Minimal and maximal elements:** An element $a \in X$ is :cloze[minimal]{hint="nothing strictly smaller"} in $X$ if $x \le a \implies x = a$, and **maximal** if $a \le x \implies x = a$.
3. **Lower and upper bounds:** An element $a \in X$ is a **lower bound** of $E$ if $a \le x$ for all $x \in E$ (denote the set of all lower bounds by $E_*$), and an **upper bound** of $E$ if $x \le a$ for all $x \in E$ (denote the set of all upper bounds by $E^*$).
4. **Infimum and supremum:** If $E_*$ has a greatest element, it is the **infimum** (greatest lower bound) $\inf E$. If $E^*$ has a least element, it is the **supremum** (least upper bound) $\sup E$.
5. **Well-ordered set:** The poset $(X, \le)$ is :cloze[well-ordered]{hint="every non-empty subset has a least element"} if every non-empty subset $E \subseteq X$ has a least element.
:::

Notice two structural consequences:

* If $E_* \cap E \neq \emptyset$, then $E_* \cap E$ is a singleton containing the unique least element of $E$, which also equals $\inf E$ (and analogously for $E^* \cap E$ and $\sup E$). In general, however, $\inf E$ and $\sup E$ need not belong to $E$.
* Every well-ordered set is automatically **totally ordered**: for any $x, y \in X$, the non-empty subset $\{x, y\}$ has a least element, forcing either $x \le y$ or $y \le x$.

---

## 2. Quick Litmus Test

1. **Least vs. minimal:** To prove $a$ is *least*, check $a \le x$ for *every* $x \in X$. To prove $a$ is *minimal*, check only that no $x \in X$ satisfies $x < a$.
2. **Supremum test:** Verify *two* conditions for $u = \sup E$: first $u \in E^*$ ($x \le u$ for all $x \in E$), and second $u \le b$ for every $b \in E^*$.
3. **Well-ordering test:** Can you find a non-empty subset $E \subseteq X$ with no least element (for example, a strictly descending sequence)? If yes, $(X, \le)$ is not well-ordered.

---

## 3. Examples, Non-Examples, and Comparison

* **Well-ordered canonical example:** $(\omega, \le)$ has least element $0$, no greatest element, and is well-ordered (compare [[well-ordering-principle]] on $\mathbb{N}$).
* **Inverse order non-example:** $\omega$ with the inverse order $\ge$ has greatest element $0$ and no least element, so it is not well-ordered.
* **Minimal without least (Halmos §14):** In $\mathcal{C} = \mathcal{P}(X) \setminus \{\emptyset\}$ ordered by $\subseteq$ (with $|X| \ge 2$), every singleton $\{x\}$ is minimal, yet $\mathcal{C}$ has no least element (see [[pitfall-countability-and-choice-misconceptions]]).
* **Multiple well-orderings of one set (Halmos §22):** Ordering $\omega$ by placing $0$ *after* all positive integers ($1 < 2 < 3 < \dots < 0$) produces a different well-ordering of $\omega$ (with both a first element $1$ and a last element $0$).

:::question[Learner-Generated Example Challenge]
Give a partially ordered set $(X, \le)$ and a subset $E \subseteq X$ that has upper bounds in $X$ but has no supremum in $X$.
:::

| Concept | Must Belong to $E$ | Unique When It Exists | Requires Comparability with All Elements of $E$ |
| :--- | :--- | :--- | :--- |
| Least element of $E$ | Yes | Yes | Yes ($a \le x$ for all $x \in E$) |
| Minimal element of $E$ | Yes | No (may have many) | No (only no $x \in E$ with $x < a$) |
| Infimum $\inf E$ in $X$ | No ($E_* \cap E$ may be $\emptyset$) | Yes (greatest in $E_*$) | Yes (lower bound of $E$ and $\ge$ all other lower bounds) |
