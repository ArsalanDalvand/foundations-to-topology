---
uid: MK-H5KEPX
kind: assertion
subtype: theorem
slug: function-composition-and-associativity
status: canonical
schema_version: 2.0.0
lang: en
title_fa: ترکیب توابع و خاصیت شرکت‌پذیری
title_en: Function Composition and Associativity
aliases: []
slogan_fa: تعریف ترکیب دو تابع و اثبات شرکت‌پذیری ترکیب
slogan_en: Definition of function composition and proof of its associativity
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
verification_tier: L0_schema
sources:
  - halmos-nst#Sec10
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_depends_sig:
  - functions-domain-range-and-restriction
rel_requires:
  - functions-domain-range-and-restriction
  - axiom-of-extension
  - relations-domain-and-range
tags:
  - composition
  - associativity
  - functions
  - relations
  - stage1-english
---

:::abstract[Core Message and Intuition]
Function composition performs in one step what two functions $f: X \to Y$ and $g: Y \to Z$ perform in succession: first apply $f$, then apply $g$. Although composition is generally **not** commutative, it is **always associative** whenever the domains and codomains match, and it specializes the relative product of binary relations (Halmos §10).
:::

---

## 1. Definition and Formal Statement

Honoring our right-to-left composition convention (see [[theory-foundations-to-topology]]), if $f: X \to Y$ and $g: Y \to Z$ are functions ([[functions-domain-range-and-restriction]]), then every element of $\operatorname{ran} f$ belongs to $\operatorname{dom} g = Y$, so $g(f(x))$ is defined for every $x \in X$. The **composite** of $f$ and $g$ is the function $g \circ f: X \to Z$ (abbreviated $gf$ in Halmos §10) defined by

$$
(g \circ f)(x) = g(f(x)) \qquad \text{for every } x \in X.
$$

:::theorem[Associativity of Function Composition (Halmos §10)]{#statement}
Suppose :hyp[$f: X \to Y$, $g: Y \to Z$, and $h: Z \to U$ are functions]{#H1}. Then both $h \circ (g \circ f)$ and $(h \circ g) \circ f$ are well-defined functions from $X$ to $U$, and :goal[composition is associative]{#G}:

$$
h \circ (g \circ f) = (h \circ g) \circ f.
$$
:::

---

## 2. Boundary Analysis: Order, Non-Commutativity, and Identity

* **Domain-range compatibility (`#H1`):** To form $g \circ f$, we need $\operatorname{ran} f \subseteq \operatorname{dom} g$. This condition can hold for $g \circ f$ without holding for $f \circ g$ (for example, when $X \neq Z$).
* **Non-commutativity:** Even when both $f \circ g$ and $g \circ f$ are defined (for instance, $f: X \to Y$ and $g: Y \to X$, or $f, g: X \to X$), the two composites need not be equal. For example, on $X = \{0, 1\}$, taking $f(x) = 0$ and $g(x) = 1$ gives $(f \circ g)(x) = 0$ whereas $(g \circ f)(x) = 1$.
* **Identity unit:** The identity map $I_X: X \to X$ acts as a multiplicative unit: for any $f: X \to Y$, $I_Y \circ f = f = f \circ I_X$.

---

## 3. Formal Proof

In Halmos §10, associativity follows immediately by evaluating both sides at an arbitrary $x \in X$ and applying [[axiom-of-extension]] to the two functions (viewed as sets of ordered pairs with common domain $X$).

:::proof[Proof of Associativity of Function Composition (Halmos §10)]{foldable}
Since $f: X \to Y$ and $g: Y \to Z$, the composite $g \circ f: X \to Z$ is defined; since $h: Z \to U$, the composite $h \circ (g \circ f): X \to U$ is defined. Similarly, $h \circ g: Y \to U$ and $(h \circ g) \circ f: X \to U$ are defined.

Let $x \in X$ be arbitrary. Applying the definition of composition twice on each side gives:

$$
(h \circ (g \circ f))(x) = h((g \circ f)(x)) = h(g(f(x))) = (h \circ g)(f(x)) = ((h \circ g) \circ f)(x).
$$

Because $h \circ (g \circ f)$ and $(h \circ g) \circ f$ have the same domain $X$ and assign the same value to every $x \in X$, they contain the exact same ordered pairs and are therefore equal by the Axiom of Extension. $\blacksquare$
:::

:::remark[Relation Composition (Relative Product) in Halmos §10]{foldable}
Functional composition is a special case of the **relative product** of relations ([[relations-domain-and-range]]). For relations $R$ from $X$ to $Y$ and $S$ from $Y$ to $Z$, Halmos §10 defines $T = S \circ R$ (written $SR$) by $x T z \iff \exists y \in Y\,(x R y \land y S z)$.

In Halmos's example on human males where $R$ means "son" and $S$ means "brother", $S \circ R$ means "nephew". When $R$ and $S$ are functions, $x R y$ and $y S z$ become $R(x) = y$ and $S(y) = z$, recovering $S(R(x)) = z$.
:::
