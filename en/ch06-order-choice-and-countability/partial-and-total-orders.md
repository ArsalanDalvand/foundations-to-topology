---
uid: MK-E61K4X
kind: concept
subtype: structure
slug: partial-and-total-orders
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ترتیب جزئی و ترتیب کلی
title_en: Partial Orders and Total Orders
aliases: []
slogan_fa: رابطهٔ بازتابی، پادمتقارن و متعدی، و زنجیرهایی که هر دو عضو در آن‌ها مقایسه‌پذیرند
slogan_en: Reflexive, antisymmetric, transitive relations, and chains where every pair is comparable
msc_primary: '06A06'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - halmos-nst#Sec14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - finite-sets-and-pigeonhole
  - relations-domain-and-range
tags:
  - set-theory
  - partial-order
  - total-order
  - chain
  - halmos
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
Order theory abstracts the familiar behavior of "less than or equal to" ($\le$) so that comparison makes sense even when some elements cannot be compared. Halmos (§14) defines partial orders, strict orders, and total orders (chains), showing how inclusion and function extension fit naturally into this framework.
:::

---

## 1. Formal Definitions

A relation $R$ in a set $X$ (see [[relations-domain-and-range]]) is **antisymmetric** if for all $x, y \in X$, the simultaneous validity of $xRy$ and $yRx$ implies $x = y$ (Halmos §14).

:::definition[Partial Order, Total Order, and Chain (Halmos Section 14)]{#definition}
A :cloze[partial order]{hint="reflexive, antisymmetric, transitive"} in a set $X$ is a relation $\le$ in $X$ that satisfies, for all $x, y, z \in X$:

1. **Reflexivity:** $x \le x$.
2. **Antisymmetry:** If $x \le y$ and $y \le x$, then $x = y$.
3. **Transitivity:** If $x \le y$ and $y \le z$, then $x \le z$.

The pair $(X, \le)$ is called a **partially ordered set** (poset). If in addition every pair $x, y \in X$ satisfies either $x \le y$ or $y \le x$, then $\le$ is called a :cloze[total order]{hint="simple or linear order"}, and $(X, \le)$ is called a **totally ordered set** or **chain**.
:::

Halmos (§14) notes that while a partially ordered set is formally an ordered pair $(X, \le)$, standard usage refers simply to "a partially ordered set $X$" once the order $\le$ is clear from context.

---

## 2. Strict vs. Weak Orders and Precedence Language

Given a partial order $\le$ in $X$, we write $y \ge x$ for the inverse relation $x \le y$. Defining $x < y$ to mean $x \le y$ and $x \neq y$ yields the corresponding **strict** relation (Halmos §14):

* **Asymmetry:** For no $x, y \in X$ do $x < y$ and $y < x$ hold simultaneously.
* **Transitivity:** If $x < y$ and $y < z$, then $x < z$.

Conversely, any relation $<$ satisfying asymmetry and transitivity recovers a partial order (its corresponding **weak** relation) via $x \le y \iff (x < y \lor x = y)$.

When $x < y$, we call $x$ a **predecessor** of $y$ and $y$ a **successor** of $x$. If $x < y < z$, then $y$ is *strictly between* $x$ and $z$; if $x < y$ and no element lies strictly between $x$ and $y$, then $x$ is an **immediate predecessor** of $y$ (and $y$ an **immediate successor** of $x$).

---

## 3. Quick Litmus Test

1. **Reflexive?** Does every element satisfy $x \le x$? (Strict $<$ fails here.)
2. **Antisymmetric?** Can two *distinct* elements satisfy both $x \le y$ and $y \le x$? If yes, it is not a partial order.
3. **Transitive?** Does $x \le y$ and $y \le z$ always force $x \le z$?
4. **Total (chain)?** Given two arbitrary elements $x, y \in X$, must one precede the other?

---

## 4. Canonical Examples from Halmos Section 14

* **Set inclusion:** For any set $X$, $(\mathcal{P}(X), \subseteq)$ is a partially ordered set. It is a total order if and only if $X = \emptyset$ or $X$ is a singleton.
* **Natural numbers:** $(\omega, \le)$ under magnitude is a total order (chain).
* **Function extension:** Let $F$ be the set of all partial functions from $X$ to $Y$ (domain $\subseteq X$, range $\subseteq Y$). Defining $f R g$ to mean $\operatorname{dom} f \subseteq \operatorname{dom} g$ and $f(x) = g(x)$ on $\operatorname{dom} f$ (i.e., $g$ extends $f$) gives a partial order—which is literally set inclusion $f \subseteq g$ inside $X \times Y$.
* **Three orders on $\omega \times \omega$ (Halmos §14):**
  1. *Dyadic rational order $R$:* $(a, b) R (x, y) \iff (2a + 1) \cdot 2^y \le (2x + 1) \cdot 2^b$, matching the usual total order on $(2a + 1)/2^b$.
  2. *Lexicographical order $S$:* $(a, b) S (x, y) \iff a < x$ or ($a = x$ and $b \le y$), a total order mimicking a dictionary.
  3. *Coordinatewise order $T$:* $(a, b) T (x, y) \iff a \le x$ and $b \le y$, a partial order that is *not* total (for instance, $(0, 1)$ and $(1, 0)$ are incomparable).
* **Non-examples:** Strict inequality $<$ on $\omega$ fails reflexivity; any equivalence relation with a class of size $\ge 2$ fails antisymmetry.

:::question[Learner-Generated Example Challenge]
Give a three-element set $X$ and a partial order $\le$ on $X$ that is neither a total order nor the equality relation.
:::

| Criterion | Partial Order | Total Order (Chain) | Equivalence Relation |
| :--- | :--- | :--- | :--- |
| Reflexive and transitive | Yes | Yes | Yes |
| Second axiom | Antisymmetric | Antisymmetric | Symmetric |
| All pairs comparable | Not required | Required | Not required |
| Canonical witness | $(\mathcal{P}(X), \subseteq)$ for $\lvert X \rvert \ge 2$ | $(\omega, \le)$ | Congruence mod $n$ |
