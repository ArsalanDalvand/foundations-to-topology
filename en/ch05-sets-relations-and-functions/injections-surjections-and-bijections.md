---
uid: MK-N6D465
kind: concept
subtype: role_concept
slug: injections-surjections-and-bijections
status: canonical
schema_version: 2.0.0
lang: en
title_fa: توابع یک‌به‌یک، پوشا و دوسویه
title_en: Injections, Surjections, and Bijections
aliases: []
slogan_fa: رده‌بندی توابع بر اساس یکتایی پیش‌تصویر و پوشش هم‌دامنه
slogan_en: Classifying functions by injectivity, surjectivity, and bijectivity
msc_primary: '03E20'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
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
  - function-composition-and-associativity
  - direct-and-inverse-images
tags:
  - injection
  - surjection
  - bijection
  - functions
  - stage1-english
---

:::abstract[Motivation and Mental Picture]
A general function $f: X \to Y$ may merge distinct inputs into the same output or miss elements of $Y$ altogether. Classifying functions by whether they preserve distinctness (**one-to-one / injective**), cover the entire target set (**onto / surjective**), or do both (**one-to-one correspondence / bijective**) isolates the exact conditions needed to reverse a function and compare set sizes (Halmos §§8, 10).
:::

---

## 1. Formal Definition

Following Halmos §8, we classify functions by their behavior on distinct arguments and on the target set $Y$.

:::definition[Injective, Surjective, and Bijective Functions (Halmos §8)]{#definition}
Let $f: X \to Y$ be a function ([[functions-domain-range-and-restriction]]).

1. **One-to-one (injective):** $f$ is :cloze[one-to-one]{hint="maps distinct inputs to distinct outputs"} (or **injective**) if it always maps distinct elements of $X$ to distinct elements of $Y$:
   $$
   \begin{aligned}
   &\forall x_1, x_2 \in X\,(x_1 \neq x_2 \to f(x_1) \neq f(x_2)), \\
   &\text{equivalently} \quad \forall x_1, x_2 \in X\,(f(x_1) = f(x_2) \to x_1 = x_2).
   \end{aligned}
   $$
2. **Onto (surjective):** $f$ maps $X$ **onto** $Y$ (or is **surjective**) if $\operatorname{ran} f = Y$, i.e., $f(X) = Y$:
   $$
   \forall y \in Y\,\exists x \in X\,(f(x) = y).
   $$
3. **One-to-one correspondence (bijective):** $f$ is a **one-to-one correspondence** between $X$ and $Y$ (or **bijective**) if $f$ is both one-to-one and onto $Y$.
:::

::::tabs
:::tab[Inverse-Image Characterizations (Halmos §10)]
Halmos §10 characterizes both properties via inverse images ([[direct-and-inverse-images]]):

* **Onto criterion:** $f: X \to Y$ maps $X$ onto $Y$ if and only if $f^{-1}(B) \neq \emptyset$ for every nonempty subset $B \subseteq Y$. Moreover, when $f$ maps $X$ onto $Y$, $f(f^{-1}(B)) = B$ for every $B \subseteq Y$ (proved in Halmos §10).
* **One-to-one criterion:** $f: X \to Y$ is one-to-one if and only if $f^{-1}(\{y\})$ is a singleton in $X$ for every $y \in \operatorname{ran} f$. Moreover, when $f$ is one-to-one, $A = f^{-1}(f(A))$ for every $A \subseteq X$ (proved in Halmos §10).
:::

:::tab[Terminology Note]
In Halmos §8, "onto" is used for surjectivity, "one-to-one" for injectivity, and "one-to-one correspondence between $X$ and $Y$" for a bijection (note that Halmos §8 also uses "injection" as a synonym for the inclusion map of a subset $X \subseteq Y$). In modern usage, *injective*, *surjective*, and *bijective* are the standard equivalents.
:::
::::

---

## 2. Quick Litmus Test

1. **Injectivity test:** Assume $f(x_1) = f(x_2)$ for arbitrary $x_1, x_2 \in X$; can you deduce $x_1 = x_2$? (To disprove, exhibit $x_1 \neq x_2$ with $f(x_1) = f(x_2)$.)
2. **Surjectivity test:** Given an arbitrary $y \in Y$, can you exhibit $x \in X$ such that $f(x) = y$? (To disprove, exhibit $y \in Y$ with $f^{-1}(\{y\}) = \emptyset$.)
3. **Codomain awareness:** Does changing the target set $Y$ (while keeping the same pairs $f$) change whether $f$ is onto? Yes—every function maps its domain onto its own range $\operatorname{ran} f$.

---

## 3. Canonical Examples and Non-Examples (Halmos §8)

* **Inclusion maps (injective):** For $X \subseteq Y$, the inclusion map $x \mapsto x$ from $X$ into $Y$ is one-to-one; it is onto only when $X = Y$ (the identity map $I_X$).
* **Canonical quotient map (surjective):** For an equivalence relation $R$ in $X$ ([[equivalence-relations-and-partitions]]), the canonical map $x \mapsto x/R$ maps $X$ onto $X/R$.
* **Induced bijection to quotient classes:** If $f: X \to Y$ is onto and $a R b \iff f(a) = f(b)$, then $g(y) = \{x \in X \mid f(x) = y\}$ defines a one-to-one correspondence from $Y$ onto $X/R$.
* **Power set vs. characteristic functions (bijective):** With $2 = \{0, 1\} = \{\emptyset, \{\emptyset\}\}$, the map $A \mapsto \chi_A$ sending each subset $A \subseteq X$ to its characteristic function $\chi_A: X \to 2$ is a one-to-one correspondence between $\mathcal{P}(X)$ and $2^X$.
* **Non-example (projections):** The projection $(x, y) \mapsto x$ from $X \times Y$ onto $X$ is generally **not** one-to-one (except in trivial special cases left as an exercise in Halmos §8).

:::question[Learner-Generated Example Challenge]
On the finite sets $X = \{0, 1\}$ and $Y = \{0, 1, 2\}$, define one function $f: X \to Y$ that is injective but not surjective, and one function $g: Y \to X$ that is surjective but not injective.
:::

| Property | Quantified Condition | Inverse-Image Signature (Halmos §10) |
| :--- | :--- | :--- |
| **Injective (one-to-one)** | $f(x_1) = f(x_2) \to x_1 = x_2$ | $\forall y \in \operatorname{ran} f$, $f^{-1}(\{y\})$ is a singleton |
| **Surjective (onto)** | $\forall y \in Y\,\exists x \in X\,(f(x) = y)$ | $\forall B \subseteq Y\,(B \neq \emptyset \to f^{-1}(B) \neq \emptyset)$ |
| **Bijective (1-to-1 corr.)** | Both injective and surjective | $\forall y \in Y$, $f^{-1}(\{y\})$ is a singleton in $X$ |
