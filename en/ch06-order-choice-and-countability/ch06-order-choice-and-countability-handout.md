---
uid: MK-6A7A9G
kind: collection
subtype: chapter_handout
slug: ch06-order-choice-and-countability-handout
status: canonical
schema_version: 2.0.0
lang: en
title_fa: جزوهٔ جمع‌بندی فصل ۶ ترتیب، اصل انتخاب و شمارش‌پذیری
title_en: 'Chapter 6 Handout: Order, Choice, and Countability'
aliases: []
slogan_fa: مرور یکپارچهٔ قضیهٔ بازگشت، ترتیب‌ها، اصل انتخاب، شرودر-برنشتاین و شمارش‌پذیری
slogan_en: Unified summary of recursion, orders, Axiom of Choice, Schröder-Bernstein, and countability
msc_primary: '03E10'
tracks:
  - pure_university
  - cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: understand
bloom_knowledge: conceptual
dok: 2
sources:
  - halmos-nst#Sec12-15,22-23
  - rudin-pma-3e#Sec2.1-2.14
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - ch05-sets-relations-and-functions-handout
  - recursion-theorem
  - axiom-of-choice
  - theorem-schroder-bernstein
  - theorem-cantor-power-set
tags:
  - chapter-handout
  - order-theory
  - axiom-of-choice
  - countability
  - schroder-bernstein
  - cantors-theorem
  - halmos
  - rudin
  - stage1-english
---

:::abstract[Chapter Roadmap and Learning Objectives]
Chapter 6 completes **Block 2 (Halmos Naive Set Theory)** and bridges directly into Rudin Chapter 2 (`2.1–2.14`). Building on [[ch05-sets-relations-and-functions-handout]] and [[theory-foundations-to-topology]], we rigorously justify recursive definitions on $\omega$, characterize finite sets, study partial/total/well orders, introduce the Axiom of Choice, prove the Schröder–Bernstein Theorem, and master countable versus uncountable sets via Cantor's diagonal argument.
:::

```mermaid
flowchart LR
    S1["12-13 Recursion & Finite Sets"] --> S2["14 Orders & Well-Ordering"]
    S2 --> S3["15 Axiom of Choice"]
    S1 --> S4["22 Equipotence & Schroder-Bernstein"]
    S3 --> S5["23 & Rudin 2.4-2.14 Countability & Cantor"]
    S4 --> S5
```

---

## 1. Recursion and Finite Sets (Halmos §§12–13 & Rudin 2.1–2.4)

Before comparing infinite sizes, Halmos grounds inductive definitions in a theorem and characterizes finiteness strictly via bijections with natural numbers:

* [[recursion-theorem]] — Halmos §§12–13: existence and uniqueness of a function $u : \omega \to X$ determined by an initial value $u(0) = a$ and a recurrence rule $u(n^+) = f(u(n))$.
* [[finite-sets-and-pigeonhole]] — Halmos §13 & Rudin 2.1–2.4: defining finite sets via bijections with $n \in \omega$ (or $J_n = \{1, \dots, n\}$), and proving no finite set is equivalent to a proper subset of itself.

---

## 2. Partial Orders, Bounds, and Well-Ordered Sets (Halmos §14)

Order relations organize sets hierarchically and supply the exact vocabulary (upper bounds, suprema, well-ordering) required throughout analysis and topology:

* [[partial-and-total-orders]] — Halmos §14: reflexive, antisymmetric, transitive relations; strict orders; chains (totally ordered sets); and canonical examples such as $(\mathcal{P}(X), \subseteq)$.
* [[bounds-supremum-and-well-ordered-sets]] — Halmos §14: upper/lower bounds, least upper bound (supremum), greatest lower bound (infimum), minimal/maximal elements, initial segments, and well-ordered sets.

---

## 3. The Axiom of Choice and Cardinal Comparison (Halmos §§15, 22)

When infinitely many nonempty sets require simultaneous selection, ordinary set axioms no longer suffice; meanwhile, injections and bijections give a rigorous notion of set size:

* [[axiom-of-choice]] — Halmos §15: the Cartesian product of any nonempty family of nonempty sets is nonempty, equivalent choice-function formulations, and its role in infinite constructions.
* [[equipotence-and-dominance]] — Halmos §22 & Rudin 2.1–2.4: equipotence $X \sim Y$ as an equivalence relation, cardinal dominance $X \precsim Y$, strict dominance $X \prec Y$, and reflexivity/transitivity.
* [[pitfall-countability-and-choice-misconceptions]] — Halmos §§15, 23 & Rudin 2.1–2.14: avoiding confusion between finite and countable sets, spotting hidden uses of Choice, and resisting finite-set intuition on infinite sets.

:::quick-check[True or False: If there exist an injection $f : X \to Y$ and an injection $g : Y \to X$, then there exists a bijection $h : X \to Y$ without needing the Axiom of Choice.]{answer="true"}
True. This is the [[theorem-schroder-bernstein|Schroeder-Bernstein Theorem]], which constructs the bijection $h$ constructively by partitioning $X$ via infinite/finite ancestor chains in $\mathrm{ZF}$ without invoking Choice.
:::

---

## 4. The Schröder–Bernstein Theorem (Halmos §22)

Mutual dominance implies equipotence, giving cardinal dominance its antisymmetry property:

* [[theorem-schroder-bernstein]] — Halmos §22: if $X \precsim Y$ and $Y \precsim X$, then $X \sim Y$, together with its converse and the comparability remark.
* [[proof-schroder-bernstein]] — Halmos §22: constructive bijection obtained by partitioning $X$ and $Y$ into $X$-originating, $Y$-originating, and infinite-regression ancestry chains.

---

## 5. Countable Sets, Countable Unions, and Cantor's Theorem (Halmos §23 & Rudin 2.4–2.14)

Countability is the smallest level of infinity, closed under subsets, countable unions, and finite Cartesian products, yet strictly exceeded by every power set:

* [[countable-sets-and-infinite-subsets]] — Halmos §23 & Rudin 2.4–2.8: aligning Rudin's and Halmos's countability terminology, the explicit bijection $\mathbb{N} \sim \mathbb{Z}$, and Rudin Theorem 2.8 (every infinite subset of a countable set is countable).
* [[countable-union-and-countability-of-q]] — Halmos §23 & Rudin 2.9–2.13: diagonal enumeration showing countable unions of countable sets are countable, induction for $A^n$, and countability of $\mathbb{N} \times \mathbb{N}$ and $\mathbb{Q}$.
* [[countability-and-hilbert-hotel-visual-lab]] — Interactive GeoGebra 2D lab illustrating Hilbert's Hotel bijections and Cantor's diagonal zigzag over $\mathbb{Q}^+$.
* [[theorem-cantor-power-set]] — Halmos §23 & Rudin 2.14: Cantor's Theorem $X \prec \mathcal{P}(X)$ and the uncountability of binary sequences $\{0, 1\}^{\mathbb{N}}$.
* [[proof-cantor-power-set]] — Halmos §23 & Rudin 2.14: Cantor's diagonal contradiction for $A = \{x \in X \mid x \notin f(x)\}$ alongside Rudin's digit-flipping proof for $\{0, 1\}^{\mathbb{N}}$.

:::remark[Notation Alignment Across Halmos and Rudin]{foldable}
Halmos indexes natural numbers from $0$ ($\omega = \mathbb{N}_0 = \{0, 1, 2, \dots\}$) and calls $X \precsim \omega$ *countable* (finite or countably infinite). Rudin indexes from $1$ ($J = \mathbb{N} = \{1, 2, 3, \dots\}$), reserves *countable* for $A \sim \mathbb{N}$, and calls finite-or-countable sets *at most countable*. Throughout this course we follow [[theory-foundations-to-topology]] (positive-integers convention) and explicitly state which convention is active.
:::

---

## 6. Overview of Unsolved Practice Topics (Halmos §§12–15, 22–23 & Rudin Ch. 2)

* **Halmos §§12–15:** Peano-style induction properties on $\omega$, finite subset closure properties, order-isomorphisms and lexicographic products, and alternative Choice applications.
* **Halmos §§22–23:** The Banach–Knaster fixed-point decomposition $f(A) = B, g(Y \setminus B) = X \setminus A$, countability of the set of all finite subsets of a countable set, and well-ordering via countable subsets.
* **Rudin Ch. 2 (`2.1–2.14`):** Countability of the set of all algebraic numbers (Rudin Ch. 2, Exercise 2) and further countability exercises.
