---
uid: MK-5QPS2K
kind: concept
subtype: structure
slug: indexed-families-and-general-cartesian-products
status: canonical
schema_version: 2.0.0
lang: en
title_fa: خانواده‌های اندیس‌دار و ضرب دکارتی تعمیم‌یافته
title_en: Indexed Families and General Cartesian Products
aliases: []
slogan_fa: تعمیم ضرب دکارتی به خانواده‌های دلخواه از مجموعه‌ها با توابع انتخاب
slogan_en: Generalizing Cartesian products to arbitrary indexed families via choice functions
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
  - halmos-nst#Sec9
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - functions-domain-range-and-restriction
  - indexed-families-of-sets
  - kuratowski-ordered-pair-and-cartesian-product
  - axiom-of-unions-and-arbitrary-intersections
tags:
  - indexed-families
  - cartesian-product
  - function-space
  - projections
  - stage1-english
---

:::abstract[Motivation and Mental Picture]
When the range of a function matters more than its rule of assignment, set theory shifts notation and calls the function an **indexed family** $\{x_i\}_{i \in I}$. Viewing families as functions unifies arbitrary unions and intersections, clarifies generalized distributive and De Morgan identities, and extends the binary Cartesian product $X \times Y$ to an arbitrary **general Cartesian product** $\prod_{i \in I} X_i$ (Halmos §9).
:::

---

## 1. Formal Definition

Following [[functions-domain-range-and-restriction]] and [[indexed-families-of-sets]], Halmos §9 formalizes an indexed family directly as a function whose domain serves as a set of labels.

:::definition[Indexed Family, Union, Intersection, and General Cartesian Product]{#definition}
Let $I$ and $X$ be sets. A :cloze[family]{hint="function viewed through its range"} in $X$ indexed by $I$ is a function $x: I \to X$. Each $i \in I$ is called an **index**, $I$ is the **index set**, the value $x_i = x(i)$ is a **term**, and the range of $x$ is an **indexed set** (written $\{x_i\}_{i \in I}$ or $\{x_i\}$).

1. **Family of subsets, union, and intersection:** A family $\{A_i\}_{i \in I}$ of subsets of $X$ is a function $A: I \to \mathcal{P}(X)$. Its **union** and (for $I \neq \emptyset$) its **intersection** are the union and intersection of its range:
   $$
   \begin{aligned}
   \bigcup_{i \in I} A_i &= \{x \in X \mid \exists i \in I\,(x \in A_i)\}, \\
   \bigcap_{i \in I} A_i &= \{x \in X \mid \forall i \in I\,(x \in A_i)\}\quad (I \neq \emptyset).
   \end{aligned}
   $$
2. **General Cartesian product:** Given a family of sets $\{X_i\}_{i \in I}$, its **Cartesian product** $\prod_{i \in I} X_i$ is the set of all families $\{x_i\}_{i \in I}$ (functions $x: I \to \bigcup_{i \in I} X_i$) such that $x_i \in X_i$ for every $i \in I$:
   $$
   \begin{aligned}
   \prod_{i \in I} X_i = \Bigl\{&x: I \to \bigcup_{i \in I} X_i \\
   &\;\Bigm|\; \forall i \in I\,(x(i) \in X_i)\Bigr\}.
   \end{aligned}
   $$
:::

Every collection $\mathcal{C}$ of sets is the range of a family: take $I = \mathcal{C}$ and let the family be the identity map on $\mathcal{C}$. Thus, working with indexed families entails no loss of generality over arbitrary collections (Halmos §9).

::::tabs
:::tab[Special Cases and Function Space]
* **Constant factors ($X_i = X$):** When every $X_i$ equals the same set $X$, the product $\prod_{i \in I} X_i$ is the **function space** $X^I$ of all functions from $I$ to $X$ (matching $Y^X \subseteq \mathcal{P}(X \times Y)$ in Halmos §8).
* **Pairs and singletons:** For an unordered pair $I = \{a, b\}$ ($a \neq b$), the map $z \mapsto (z_a, z_b)$ gives a bijection between $\prod_{i \in I} X_i$ and $X_a \times X_b$ ([[kuratowski-ordered-pair-and-cartesian-product]]). For $I = \{a\}$, $\prod_{i \in I} X_i$ is identified with $X_a$.
* **Ordered tuples:** Ordered triples, quadruples, and so on are defined as families whose index sets are unordered triples, quadruples, and so on.
:::

:::tab[Projections and Coordinates]
Let $X = \prod_{i \in I} X_i$ and let $J \subseteq I$. Restricting each function $x \in X$ to $J$ defines the **projection** $f_J: X \to \prod_{i \in J} X_i$ given by $(f_J(x))_i = x_i$ for every $i \in J$.

When $J = \{j\}$ is a singleton, we write $f_j: X \to X_j$, and the value $f_j(x) = x_j$ is called the **projection of $x$ onto $X_j$**, or the **$j$-coordinate** of $x$. A function whose domain is $\prod_{i \in I} X_i$ is called a function of **several variables** (and on $X_a \times X_b$, a function of **two variables**).
:::
::::

---

## 2. Algebraic Laws for Indexed Families (Halmos §9)

The binary laws of [[set-algebra-laws]] and [[complements-de-morgan-and-axiom-of-powers]] generalize directly to arbitrary indexed families:

1. **Generalized associative law for unions:** If $\{I_j\}_{j \in J}$ is a family of index sets, $K = \bigcup_{j \in J} I_j$, and $\{A_k\}_{k \in K}$ is a family of sets, then
   $$
   \bigcup_{k \in K} A_k = \bigcup_{j \in J}\left(\bigcup_{i \in I_j} A_i\right).
   $$
2. **Generalized distributive laws:** If $\{A_i\}_{i \in I}$ is a family of subsets of $X$ and $B \subseteq X$, then
   $$
   \begin{aligned}
   B \cap \bigcup_{i \in I} A_i &= \bigcup_{i \in I}(B \cap A_i), \\
   B \cup \bigcap_{i \in I} A_i &= \bigcap_{i \in I}(B \cup A_i)\quad (I \neq \emptyset).
   \end{aligned}
   $$
3. **De Morgan's laws for families:** Within a reference set $X$, complementation converts unions of families into intersections and vice versa ([[complements-de-morgan-and-axiom-of-powers]]), which Halmos notes can also be used to derive the generalized associative and commutative laws for intersections from those for unions:
   $$
   \begin{aligned}
   X \setminus \bigcup_{i \in I} A_i &= \bigcap_{i \in I} (X \setminus A_i), \\
   X \setminus \bigcap_{i \in I} A_i &= \bigcup_{i \in I} (X \setminus A_i)\quad (I \neq \emptyset).
   \end{aligned}
   $$

---

## 3. Quick Litmus Test

1. **Function check:** Is the family $\{x_i\}_{i \in I}$ well-defined as a function assigning a single value $x_i$ to every $i \in I$?
2. **Non-emptiness for intersections:** Before forming $\bigcap_{i \in I} A_i$, have you verified $I \neq \emptyset$? (An empty union is $\emptyset$, whereas an empty intersection is undefined; see [[pitfall-unrestricted-comprehension-and-empty-intersection]].)
3. **Coordinate membership:** Does a candidate element $x \in \prod_{i \in I} X_i$ satisfy $x(i) \in X_i$ for *every* $i \in I$?

---

## 4. Examples, Non-Examples, and Comparison

* **Canonical example (binary union via $I = 2$):** Using Halmos's convention $2 = \{0, 1\} = \{\emptyset, \{\emptyset\}\}$ (Halmos §8), a family $\{A_i\}_{i \in 2}$ has range $\{A_0, A_1\}$ and union $\bigcup_{i \in 2} A_i = A_0 \cup A_1$.
* **Canonical example (function space $2^X$):** Taking $X_x = 2 = \{0, 1\}$ for every $x \in X$ gives $\prod_{x \in X} 2 = 2^X$, the set of all characteristic functions $\chi_A: X \to 2$ (Halmos §8).
* **Non-example (violating a coordinate constraint):** Let $I = \{0, 1\}$, $X_0 = \{a\}$, and $X_1 = \{b\}$. The constant function $x(0) = a$, $x(1) = a$ belongs to $(X_0 \cup X_1)^I$ but **not** to $\prod_{i \in I} X_i$, because $x(1) = a \notin X_1$.

:::question[Learner-Generated Example Challenge]
Construct a family $\{X_i\}_{i \in I}$ with index set $I = \{0, 1, 2\}$ where every $X_i$ is nonempty and write down one explicit function $x \in \prod_{i \in I} X_i$ together with its projection $f_{\{0, 2\}}(x)$.
:::

| Criterion | Binary Product $X \times Y$ | General Product $\prod_{i \in I} X_i$ |
| :--- | :--- | :--- |
| Elements | Kuratowski ordered pairs $(x, y)$ | Functions $x: I \to \bigcup_{i \in I} X_i$ with $x(i) \in X_i$ |
| Number of factors | Exactly two ($X$ and $Y$) | Any index set $I$ (finite or infinite) |
| Coordinate extraction | First and second projections | Projection maps $f_j(x) = x_j$ and partial projections $f_J$ |
