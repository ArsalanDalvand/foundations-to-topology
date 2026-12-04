---
uid: MK-28B7R9
kind: collection
subtype: chapter_handout
slug: ch05-sets-relations-and-functions-handout
status: canonical
schema_version: 2.0.0
lang: en
title_fa: جزوه فصل ۵ مجموعه‌ها، روابط و توابع
title_en: Chapter 5 Handout Sets, Relations, and Functions
aliases: []
slogan_fa: جمع‌بندی ساختاریافتهٔ اصول موضوع مجموعه‌ها، روابط هم‌ارزی و نظریهٔ توابع
slogan_en: Structured synthesis of set axioms, equivalence relations, and function theory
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
  - halmos-nst#Sec1-10
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
  - ch04-induction-and-recursion-handout
tags:
  - chapter-handout
  - set-theory
  - relations
  - functions
  - halmos
  - stage1-english
---

:::abstract[Chapter Roadmap and Learning Objectives]
Chapter 5 launches **Block 2 (Halmos)** by covering Paul R. Halmos, *Naive Set Theory*, §§1–10. Building on our proof and quantifier toolkit from [[ch04-induction-and-recursion-handout]] and the standing conventions in [[theory-foundations-to-topology]], we construct set theory axiomatically from Extension through Powers, define Kuratowski ordered pairs, relations, equivalence partitions, functions, indexed families, general Cartesian products, composition, and invertibility.
:::

```mermaid
flowchart LR
    S1["1-5 Axioms of Set Theory"] --> S2["6-7 Pairs & Relations"]
    S2 --> S3["8 Functions & Images"]
    S3 --> S4["9 Families & Products"]
    S4 --> S5["10 Composites & Inverses"]
```

---

## 1. Foundational Set Axioms (Halmos §§1–5)

Halmos develops naive axiomatic set theory by introducing five core axioms that guarantee which sets exist while preventing paradoxical totalities such as the "set of all sets":

* [[axiom-of-extension]] — Halmos §1: two sets are equal if and only if they have the same elements, together with subset inclusion ($\subseteq$ vs. $\subsetneq$).
* [[axiom-of-specification-and-russells-paradox]] — Halmos §2: separating a subset $\{x \in A \mid S(x)\}$ from an existing set $A$, and Russell's paradox showing no universal set exists.
* [[axiom-of-pairing]] — Halmos §3: the empty set $\emptyset$, and existence of unordered pairs $\{a, b\}$ and singletons $\{a\}$ for any sets $a$ and $b$.
* [[axiom-of-unions-and-arbitrary-intersections]] — Halmos §4: existence of $\bigcup \mathcal{C}$ for arbitrary collections $\mathcal{C}$, binary unions, and intersections $\bigcap \mathcal{C}$ of nonempty collections.
* [[complements-de-morgan-and-axiom-of-powers]] — Halmos §5: relative complements $A \setminus B$, De Morgan's laws, Boolean identities, and the Axiom of Powers guaranteeing $\mathcal{P}(X)$.
* [[pitfall-unrestricted-comprehension-and-empty-intersection]] — Halmos §§2, 4: why forming $\{x \mid S(x)\}$ without a bounding set and taking $\bigcap \emptyset$ both break down.

---

## 2. Ordered Pairs, Relations, and Equivalence Partitions (Halmos §§6–7)

With pairing and power sets in hand, Halmos encodes order purely inside set theory and builds the theory of binary relations and quotient sets:

* [[kuratowski-ordered-pair-and-cartesian-product]] — Halmos §6: Kuratowski's construction $(a, b) = \{\{a\}, \{a, b\}\}$, the fundamental pair-equality property, and the binary Cartesian product $A \times B \subseteq \mathcal{P}(\mathcal{P}(A \cup B))$.
* [[relations-domain-and-range]] — Halmos §7: binary relations $R \subseteq X \times Y$, domain $\operatorname{dom} R$, range $\operatorname{ran} R$, projections, and reflexive/symmetric/transitive properties.
* [[equivalence-relations-and-partitions]] — Halmos §7: equivalence classes $x/R$, quotient sets $X/R$, and the canonical bijection between equivalence relations on $X$ and partitions of $X$.

:::quick-check[True or False: In Halmos's set-theoretic construction, an ordered pair $(a, b) = \{\{a\}, \{a, b\}\}$ satisfies $(a, b) = (x, y)$ if and only if $a = x$ and $b = y$, allowing $A \times B$ to be constructed strictly from Pairing, Unions, Powers, and Specification.]{answer="true"}
True. With Kuratowski's definition $(a, b) = \{\{a\}, \{a, b\}\} \in \mathcal{P}(\mathcal{P}(A \cup B))$, the characterizing property $(a, b) = (x, y) \iff (a = x \land b = y)$ follows by checking $a = b$ versus $a \neq b$, and Specification cuts out $A \times B$ inside $\mathcal{P}(\mathcal{P}(A \cup B))$.
:::

---

## 3. Functions, Direct Images, and Inverse Images (Halmos §§8, 10)

A function is a single-valued relation whose domain is all of $X$. Pushing subsets forward vs. pulling them backward reveals a striking asymmetry:

* [[functions-domain-range-and-restriction]] — Halmos §8: functions $f: X \to Y$, function space $Y^X \subseteq \mathcal{P}(X \times Y)$, inclusion and identity maps, restriction $f \mid A$ and extension, projections, canonical maps, and characteristic functions $\chi_A: X \to 2$.
* [[direct-and-inverse-images]] — Halmos §§8, 10: direct image $f(A)$, inverse image $f^{-1}(B)$, containment identities $f(f^{-1}(B)) \subseteq B$ and $A \subseteq f^{-1}(f(A))$, and exact preservation of unions, intersections, and complements by $f^{-1}$.
* [[pitfall-direct-vs-inverse-image-identities]] — Halmos §§8, 10: why direct images fail to preserve intersections and complements in general, whereas inverse images preserve all Boolean set operations.

---

## 4. Indexed Families and General Cartesian Products (Halmos §9)

Reinterpreting a function $x: I \to X$ through its range yields indexed families and extends $X \times Y$ to arbitrary index sets:

* [[indexed-families-and-general-cartesian-products]] — Halmos §9: families $\{x_i\}_{i \in I}$, arbitrary unions $\bigcup_{i \in I} A_i$ and intersections $\bigcap_{i \in I} A_i$ ($I \neq \emptyset$), generalized associative, distributive, and De Morgan laws, the general Cartesian product $\prod_{i \in I} X_i$, function spaces $X^I$, and coordinate projections $f_J, f_j$.

---

## 5. Composition, Bijections, and Inverse Functions (Halmos §§8, 10)

Halmos §10 unifies functional composition and inversion, connecting them directly to the algebra of relations:

* [[function-composition-and-associativity]] — Halmos §10: right-to-left composite $(g \circ f)(x) = g(f(x))$, non-commutativity, associativity $h \circ (g \circ f) = (h \circ g) \circ f$, and relation composition (relative product).
* [[injections-surjections-and-bijections]] — Halmos §§8, 10: one-to-one (injective), onto (surjective), and one-to-one correspondence (bijective) functions, together with Halmos's inverse-image characterizations and canonical examples.
* [[inverse-functions-and-invertibility-criterion]] — Halmos §10: existence and uniqueness of the point-level inverse function $f^{-1}: Y \to X$ if and only if $f$ is bijective, and the composition inversion law $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$.

:::remark[Notation Bridge Between Halmos and Course Conventions]{foldable}
Halmos writes $\subset$ for general subset inclusion, $A - B$ for set difference, and $gf$ for composition. Throughout this course (see [[theory-foundations-to-topology]]), we write $\subseteq$ (reserving $\subsetneq$ for strict inclusion), $A \setminus B$ for set difference, and $g \circ f$ for right-to-left composition, while preserving Halmos's exact mathematical definitions and proofs.
:::

---

## 6. Overview of Halmos §§1–10 Exercises (Unsolved Practice Topics)

* **§§1–5:** Subset transitivity, vacuum/empty-set identities, power-set inclusions, symmetric difference laws, and Boolean identities.
* **§§6–7:** Alternative ordered-pair encodings, Cartesian product distributivity, reflexivity/symmetry/transitivity independence, and relation properties.
* **§§8–10:** Cardinality of $Y^{\emptyset}$ and $\emptyset^X$, projection injectivity edge cases, generalized commutativity and product-of-unions identities, and characterizations of injectivity and surjectivity via left/right inverses and direct images.
