---
uid: MK-JWN2AN
kind: concept
subtype: role_concept
slug: direct-and-inverse-images
status: canonical
schema_version: 2.0.0
lang: en
title_fa: تصویر مستقیم و تصویر وارون
title_en: Direct and Inverse Images
aliases: []
slogan_fa: نگاشت زیرمجموعه‌ها توسط تابع و رفتار آن با اعمال مجموعه‌ای
slogan_en: Action of a function on subsets via direct and inverse images
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
  - halmos-nst#Sec8
  - halmos-nst#Sec10
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - functions-domain-range-and-restriction
tags:
  - set-theory
  - functions
  - direct-image
  - inverse-image
  - stage1-english
---

:::abstract[Motivation and Intuition]
Every function $f: X \to Y$ (see [[functions-domain-range-and-restriction]]) acts not only on elements, but also on subsets via [[power-set]]: forward by taking images in $\mathcal{P}(Y)$ and backward by pulling subsets of $Y$ back to $\mathcal{P}(X)$. Halmos (§10) stresses that the backward map $f^{-1}$ preserves every Boolean set operation cleanly.
:::

---

## 1. Formal Definitions

:::definition[Direct Image and Inverse Image]{#definition}
Let $f: X \to Y$ be a function (Halmos §§8, 10).

1. **Direct image (§8):** For $A \subseteq X$, the :cloze[image]{hint="set of all f(x) for x in A"} (or *direct image*) of $A$ under $f$ is the subset of $Y$ given by

$$
f(A) = \{y \in Y : \exists x \in A\,(f(x) = y)\}.
$$

2. **Inverse image (§10):** The *inverse* $f^{-1}: \mathcal{P}(Y) \to \mathcal{P}(X)$ assigns to each $B \subseteq Y$ its :cloze[inverse image]{hint="set of all x in X with f(x) in B"}:

$$
f^{-1}(B) = \{x \in X : f(x) \in B\}.
$$
:::

Note that $f(X) = \operatorname{ran} f$, so $f$ maps $X$ onto $Y$ if and only if $f(X) = Y$. Halmos (§8) observes that writing $f(A)$ is mildly ambiguous if $A$ is simultaneously an element and a subset of $X$, a harmless abuse resolved by context.

---

## 2. Exact Boolean Identities (Halmos Section 10)

For any family $\{B_i\}$ of subsets of $Y$ and any subset $B \subseteq Y$, the algebraic behavior of $f^{-1}$ is unexceptionable (Halmos §10):

$$
f^{-1}\!\left(\bigcup_i B_i\right) = \bigcup_i f^{-1}(B_i), \qquad
f^{-1}\!\left(\bigcap_i B_i\right) = \bigcap_i f^{-1}(B_i), \qquad
f^{-1}(Y \setminus B) = X \setminus f^{-1}(B).
$$

Halmos verifies the last two directly by reversible steps: $x \in f^{-1}(\bigcap_i B_i) \iff f(x) \in B_i$ for all $i \iff x \in f^{-1}(B_i)$ for all $i \iff x \in \bigcap_i f^{-1}(B_i)$. Similarly, $x \in f^{-1}(Y \setminus B) \iff f(x) \in Y \setminus B \iff x \notin f^{-1}(B) \iff x \in X \setminus f^{-1}(B)$, so inversion commutes with complementation.

For direct images, $f(\bigcup_i A_i) = \bigcup_i f(A_i)$ holds for every family $\{A_i\}$ of subsets of $X$, but the corresponding identities for intersections and complements fail in general (see [[pitfall-direct-vs-inverse-image-identities]]).

---

## 3. Round-Trip Inclusions and Composition

Halmos (§10) proves four basic connections between images and inverse images for $A \subseteq X$ and $B \subseteq Y$:

1. **$f(f^{-1}(B)) \subseteq B$:** If $y \in f(f^{-1}(B))$, then $y = f(x)$ for some $x \in f^{-1}(B)$, so $y = f(x) \in B$.
2. **$f(f^{-1}(B)) = B$ if $f$ maps $X$ onto $Y$:** If $y \in B$, surjectivity gives $x \in X$ with $f(x) = y$, so $x \in f^{-1}(B)$ and $y \in f(f^{-1}(B))$.
3. **$A \subseteq f^{-1}(f(A))$:** If $x \in A$, then $f(x) \in f(A)$, so $x \in f^{-1}(f(A))$.
4. **$A = f^{-1}(f(A))$ if $f$ is one-to-one:** If $x \in f^{-1}(f(A))$, then $f(x) = f(u)$ for some $u \in A$; injectivity forces $x = u \in A$.

Additionally, Halmos (§10) shows that for composable functions $f: X \to Y$ and $g: Y \to Z$ (using the standard right-to-left composition $(g \circ f)(x) = g(f(x))$; see [[function-composition-and-associativity]]), the inverse image of a composite reverses order: $(g \circ f)^{-1}(C) = f^{-1}(g^{-1}(C))$ for every $C \subseteq Z$. See [[injections-surjections-and-bijections]] for inverse-image criteria for injectivity and surjectivity.

:::question[Learner-Generated Example]
Let $f: \{0, 1, 2\} \to \{0, 1\}$ be given by $f(0) = 0$, $f(1) = 0$, and $f(2) = 1$. Compute $f^{-1}(\{0\})$, $f^{-1}(\{1\})$, and $f^{-1}(f(\{0\}))$.
:::
