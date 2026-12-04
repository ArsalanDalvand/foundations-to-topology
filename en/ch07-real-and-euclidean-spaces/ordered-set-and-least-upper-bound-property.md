---
uid: MK-3C254X
kind: concept
subtype: structure
slug: ordered-set-and-least-upper-bound-property
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ۱.۵–۱.۱۰ — مجموعهٔ مرتب و خاصیت کوچک‌ترین کران بالا
title_en: 1.5–1.10 — Ordered Sets and the Least-Upper-Bound Property
aliases:
  - Ordered Set
  - Supremum and Infimum
  - Least-Upper-Bound Property
slogan_fa: تعریف ترتیب اکید، کران بالا و پایین، سوپریمم، اینفیمم و خاصیت کوچک‌ترین کران بالا
slogan_en: Strict order, upper and lower bounds, supremum, infimum, and the least-upper-bound property.
msc_primary: '26A03'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - rudin-pma-3e#Sec1.5-1.10:p3-4
  - bergman-rudin-notes#p3-4
authors:
  - human:arsalan-dalvand
created: '2026-12-03T22:47:29Z'
updated: '2026-12-03T22:47:29Z'
rel_requires:
  - partial-and-total-orders
  - bounds-supremum-and-well-ordered-sets
tags:
  - ordered-set
  - supremum
  - infimum
  - least-upper-bound-property
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
To isolate why $\mathbb{Q}$ has order gaps ([[theorem-irrationality-of-sqrt2]]) while $\mathbb{R}$ does not, Rudin separates order structure from arithmetic. Defining strict orders, upper and lower bounds, supremum, infimum, and the least-upper-bound property captures completeness purely in terms of the order relation $<$.
:::

---

## 1. Orders and Ordered Sets (Rudin Definitions 1.5–1.6)

:::definition[Order and Ordered Set (Rudin Definitions 1.5 and 1.6)]{#definition}
Let $S$ be a set. An :cloze[order]{hint="strict total order relation"} on $S$ is a relation, denoted by $<$, with the following two properties:

1. **(i) Trichotomy:** If $x \in S$ and $y \in S$, then one and only one of the statements $x < y$, $x = y$, $y < x$ is true.
2. **(ii) Transitivity:** If $x, y, z \in S$, if $x < y$ and $y < z$, then $x < z$.

An :cloze[ordered set]{hint="set equipped with an order"} is a set $S$ in which an order is defined.
:::

We write $y > x$ in place of $x < y$, and $x \le y$ to mean $x < y$ or $x = y$ (equivalently, the negation of $x > y$). For example, $\mathbb{Q}$ is an ordered set when $r < s$ means $s - r$ is a positive rational number.

:::remark[Bergman Erratum on Rudin Definition 1.5 Printing Nuance]{foldable}
In earlier printings of the 3rd edition of Rudin's *Principles of Mathematical Analysis* (p. 3), Definition 1.5(ii) contained a typographical error printing the hypothesis as "$x < y$ and $y < x$" instead of "$x < y$ and $y < z$." As George Bergman notes in his *Errata and Addenda* (p. 1 and p. 4), this typo is the standard diagnostic for identifying earlier printings and was corrected in later printings.
:::

---

## 2. Bounds, Supremum, Infimum, and the LUB Property (Rudin Definitions 1.7–1.10)

:::definition[Bounds, Supremum, Infimum, and LUB Property (Rudin Definitions 1.7, 1.8, and 1.10)]{#def-lub}
Suppose $S$ is an ordered set and $E \subseteq S$.

1. **Bounded above / upper bound (1.7):** If there exists $\beta \in S$ such that $x \le \beta$ for every $x \in E$, then $E$ is **bounded above**, and $\beta$ is an **upper bound** of $E$. Lower bounds and **bounded below** are defined identically with $\ge$ in place of $\le$.
2. **Supremum / least upper bound (1.8):** Suppose $E$ is bounded above and there exists $\alpha \in S$ such that:
   * **(i)** $\alpha$ is an upper bound of $E$;
   * **(ii)** if $\gamma < \alpha$, then $\gamma$ is not an upper bound of $E$.
   Then $\alpha$ is the **least upper bound** or :cloze[supremum]{hint="least upper bound of E"} of $E$, written $\alpha = \sup E$. By (ii), at most one such $\alpha$ exists.
3. **Infimum / greatest lower bound (1.8):** If $E$ is bounded below, $\alpha = \inf E$ means $\alpha$ is a lower bound of $E$ and no $\beta > \alpha$ is a lower bound of $E$.
4. **Least-upper-bound property (1.10):** An ordered set $S$ has the :cloze[least-upper-bound property]{hint="every nonempty subset bounded above has a supremum in S"} if every nonempty subset $E \subseteq S$ that is bounded above has a supremum $\sup E \in S$.
:::

As Bergman notes (p. 4), condition 1.8(ii) is logically equivalent to its contrapositive: *if $\gamma \in S$ is an upper bound of $E$, then $\gamma \ge \alpha$*.

---

## 3. Quick Litmus Test

1. **Order check:** Does $<$ satisfy both trichotomy (every pair $x, y$ is comparable in exactly one way) and transitivity ($x < y$ and $y < z \implies x < z$)?
2. **Supremum check:** To verify $\alpha = \sup E$, check *both* (i) $x \le \alpha$ for all $x \in E$ and (ii) every $\gamma < \alpha$ fails to bound $E$ above (equivalently, every upper bound $\gamma$ satisfies $\alpha \le \gamma$).
3. **LUB-property check:** Before asserting $\sup E$ exists, verify that $E \neq \emptyset$, $E$ is bounded above, and the ambient set $S$ has the least-upper-bound property (see [[pitfall-supremum-vs-maximum]]).

---

## 4. Rudin Examples 1.9 and Comparison

* **Example 1.9(a) ($\mathbb{Q}$ lacks the LUB property — upper side):** For $A = \{p \in \mathbb{Q} \mid p > 0,\ p^2 < 2\}$ and $B = \{p \in \mathbb{Q} \mid p > 0,\ p^2 > 2\}$ ([[theorem-irrationality-of-sqrt2]]), the upper bounds of $A$ in $\mathbb{Q}$ are precisely the members of $B$. Since $B$ has no smallest member, $A$ has no supremum in $\mathbb{Q}$.
* **Example 1.9(a) ($\mathbb{Q}$ lacks the GLB property — lower side):** The lower bounds of $B$ in $\mathbb{Q}$ consist of $A$ together with all $r \in \mathbb{Q}$ with $r \le 0$. Since $A$ has no largest member (earlier printings spell "largest" as "lasgest"), $B$ has no infimum in $\mathbb{Q}$.
* **Example 1.9(b) ($\sup E$ may or may not lie in $E$):** Let $E_1 = \{r \in \mathbb{Q} \mid r < 0\}$ and $E_2 = \{r \in \mathbb{Q} \mid r \le 0\}$. Then $\sup E_1 = \sup E_2 = 0$, with $0 \notin E_1$ and $0 \in E_2$.
* **Example 1.9(c) (Supremum inside, infimum outside):** For $E = \{1/n \mid n = 1, 2, 3, \dots\}$, we have $\sup E = 1 \in E$ and $\inf E = 0 \notin E$.

:::question[Learner-Generated Example Challenge]
Construct a nonempty subset $E$ of the ordered set $S = \mathbb{Q} \setminus \{1\}$ (with the usual order) that is bounded above in $S$ and has a supremum in $\mathbb{R}$, yet has no supremum in $S$.
:::

| Feature | Rudin Ordered Set (Def. 1.5) | General Poset ([[partial-and-total-orders]]) |
| :--- | :--- | :--- |
| Primitive relation | Strict $<$ (irreflexive, trichotomous) | Weak $\le$ (reflexive, antisymmetric, transitive) |
| Comparability | Always total (every $x, y$ comparable) | May have incomparable pairs |
| Role of LUB property | Defines order completeness (e.g., $\mathbb{R}$) | Specialized via lattices and [[bounds-supremum-and-well-ordered-sets]] |
