---
uid: MK-XJRNZ6
kind: assertion
subtype: theorem
slug: inverse-functions-and-invertibility-criterion
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تابع وارون و معیار وارون‌پذیری
title_en: Inverse Functions and Invertibility Criterion
aliases: []
slogan_fa: یک تابع دقیقاً زمانی وارون‌پذیر است که دوسویه باشد
slogan_en: A function is invertible if and only if it is bijective
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: analyze
bloom_knowledge: conceptual
dok: 3
verification_tier: L0_schema
sources:
  - halmos-nst#Sec10
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_depends_sig:
  - injections-surjections-and-bijections
  - function-composition-and-associativity
rel_requires:
  - injections-surjections-and-bijections
  - direct-and-inverse-images
  - axiom-of-extension
tags:
  - inverse-function
  - invertibility
  - bijection
  - composition
  - stage1-english
---

:::abstract[Core Message and Intuition]
Every function $f: X \to Y$ induces a backward set map $f^{-1}: \mathcal{P}(Y) \to \mathcal{P}(X)$ via inverse images, and a converse relation $f^{-1}$ from $Y$ to $X$. However, this converse relation is itself a **function from $Y$ to $X$**—uniquely undoing $f$ pointwise—if and only if $f$ is a **bijection**, and inversion reverses the order of composition: $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ (Halmos §10).
:::

---

## 1. Formal Statement

In Halmos §10, for a one-to-one function $f: X \to Y$, $f^{-1}$ is given a second interpretation as the function with domain $\operatorname{ran} f$ sending each $y \in \operatorname{ran} f$ to the unique $x \in X$ with $f(x) = y$. Requiring $\operatorname{dom} f^{-1} = Y$ yields the exact invertibility criterion.

:::theorem[Invertibility Criterion and Inverse of a Composite (Halmos §10)]{#statement}
Let :hyp[$f: X \to Y$ be a function]{#H1} ([[functions-domain-range-and-restriction]]).

1. **Existence and uniqueness of the inverse function:** There exists a :goal[unique inverse function $f^{-1}: Y \to X$]{#G} satisfying
   $$
   f^{-1}(y) = x \iff f(x) = y \qquad (\forall x \in X,\,\forall y \in Y)
   $$
   (equivalently, $f^{-1} \circ f = I_X$ and $f \circ f^{-1} = I_Y$) **if and only if** $f$ is a **bijection** (one-to-one and onto $Y$; see [[injections-surjections-and-bijections]]).
2. **Inverse of a composite:** If $f: X \to Y$ and $g: Y \to Z$ are functions, then their inverse-image maps $\mathcal{P}(Z) \to \mathcal{P}(X)$ satisfy
   $$
   (g \circ f)^{-1} = f^{-1} \circ g^{-1}.
   $$
   In particular, when $f$ and $g$ are bijections, $g \circ f: X \to Z$ is invertible with point-level inverse $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.
:::

---

## 2. Necessity of Both Conditions and Notation Caution

* **Why injectivity is needed:** If $f$ is not one-to-one, there exist $x_1 \neq x_2$ in $X$ with $f(x_1) = f(x_2) = y$. Then the converse relation $f^{-1}$ contains both $(y, x_1)$ and $(y, x_2)$, violating the single-valued requirement of a function.
* **Why surjectivity is needed:** If $f$ is one-to-one but not onto $Y$, then $f^{-1}$ is a well-defined function on $\operatorname{ran} f \subsetneq Y$, not on all of $Y$; any $y \in Y \setminus \operatorname{ran} f$ has no preimage.
* **Two uses of $f^{-1}$ (Halmos §10):** For *every* function $f$, $f^{-1}(B) \subseteq X$ is defined for subsets $B \subseteq Y$ ([[direct-and-inverse-images]]). Only when $f$ is one-to-one does $f^{-1}(y) \in X$ denote a single element for $y \in \operatorname{ran} f$, with $f^{-1}(\{y\}) = \{f^{-1}(y)\}$.

---

## 3. Formal Proof

The proof combines Halmos §10's converse relation characterization ($\operatorname{dom} R^{-1} = \operatorname{ran} R$ and $\operatorname{ran} R^{-1} = \operatorname{dom} R$) with Halmos's verbatim proof of $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.

:::proof[Proof of the Invertibility Criterion and Composition Inversion Law (Halmos §10)]{foldable}
**Part 1 (Invertibility iff bijectivity).** Consider the converse relation $f^{-1} = \{(y, x) \in Y \times X \mid (x, y) \in f\}$ from $Y$ to $X$. By Halmos §10, $\operatorname{dom} f^{-1} = \operatorname{ran} f$ and $\operatorname{ran} f^{-1} = \operatorname{dom} f = X$.

($\Leftarrow$) Suppose $f$ is bijective. Because $f$ is onto $Y$, $\operatorname{dom} f^{-1} = \operatorname{ran} f = Y$. Because $f$ is one-to-one, for each $y \in Y$ the set $f^{-1}(\{y\})$ is a singleton, so there is a unique $x \in X$ with $(y, x) \in f^{-1}$.

Hence $f^{-1}: Y \to X$ is a function satisfying $f^{-1}(y) = x \iff f(x) = y$, which gives $f^{-1}(f(x)) = x$ and $f(f^{-1}(y)) = y$. Uniqueness follows from [[axiom-of-extension]]: any $h: Y \to X$ with $h(y) = x \iff f(x) = y$ has the exact same ordered pairs as $f^{-1}$.

($\Rightarrow$) Conversely, suppose a function $h: Y \to X$ satisfies $h(y) = x \iff f(x) = y$ for all $x \in X$ and $y \in Y$. For any $y \in Y$, setting $x = h(y) \in X$ gives $f(x) = y$, so $f$ is onto $Y$. If $f(x_1) = f(x_2) = y$, then $x_1 = h(y) = x_2$, so $f$ is one-to-one. Thus $f$ is bijective.

**Part 2 (Inverse of a composite, Halmos §10 verbatim).** Let $f: X \to Y$, $g: Y \to Z$, $x \in X$, and $C \subseteq Z$. Then:

$$
x \in (g \circ f)^{-1}(C) \iff g(f(x)) \in C \iff f(x) \in g^{-1}(C) \iff x \in f^{-1}(g^{-1}(C)).
$$

Every step is reversible, so $(g \circ f)^{-1}(C) = (f^{-1} \circ g^{-1})(C)$ for all $C \subseteq Z$; hence $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$ on $\mathcal{P}(Z)$. When $f$ and $g$ are bijections, taking $C = \{z\}$ shows $(g \circ f)^{-1}(\{z\}) = \{f^{-1}(g^{-1}(z))\}$, so the point-level inverse of $g \circ f$ is $f^{-1} \circ g^{-1}$. $\blacksquare$
:::
