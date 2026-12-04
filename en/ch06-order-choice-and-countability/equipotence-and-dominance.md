---
uid: MK-843DMF
kind: concept
subtype: structure
slug: equipotence-and-dominance
status: canonical
schema_version: 2.0.0
lang: en
title_fa: هم‌توانی و برتری کاردینالی
title_en: Equipotence and Cardinal Dominance
aliases: []
slogan_fa: مقایسهٔ اندازهٔ مجموعه‌ها از طریق وجود تناظر یک‌به‌یک و تابع یک‌به‌یک
slogan_en: Comparing set sizes via bijections (equipotence) and injections (dominance)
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
  - halmos-nst#Sec22
  - halmos-nst#Sec23
  - rudin-pma-3e#Sec2.1-2.4
authors:
  - human:arsalan-dalvand
created: '2026-12-03T21:45:01Z'
updated: '2026-12-03T21:45:01Z'
rel_requires:
  - finite-sets-and-pigeonhole
  - injections-surjections-and-bijections
  - equivalence-relations-and-partitions
tags:
  - set-theory
  - equipotence
  - dominance
  - cardinality
  - halmos
  - rudin
  - stage1-english
---

:::abstract[Motivation and Core Intuition]
For finite sets, "having the same number of elements" is straightforward; for infinite sets, that phrase becomes vague, whereas one-to-one correspondence remains completely precise (Rudin 2.4, Halmos §22). Equipotence ($\sim$) and cardinal dominance ($\preceq$, $\prec$) let us compare the sizes of arbitrary sets directly through bijections and injections.
:::

---

## 1. Formal Definitions

:::definition[Equipotence, Dominance, and Strict Dominance (Halmos Sections 22-23 and Rudin 2.3)]{#definition}
Let $A$ and $B$ be arbitrary sets (see [[injections-surjections-and-bijections]]).

1. **Equipotence (equivalence):** $A$ and $B$ are :cloze[equipotent]{hint="equivalent, same cardinal number"} (written $A \sim B$) if there exists a bijection (one-to-one mapping onto) $f : A \to B$.
2. **Cardinal dominance:** $B$ :cloze[dominates]{hint="injection from A into B"} $A$ (written $A \preceq B$) if $A$ is equivalent to a subset of $B$; equivalently, there exists an injection $f : A \to B$.
3. **Strict dominance:** $B$ **strictly dominates** $A$ (written $A \prec B$) if $A \preceq B$ and $B \not\preceq A$ (equivalently, $A \preceq B$ and $A \not\sim B$).

$$
A \sim B \iff \exists f : A \to B \text{ bijective},
\qquad
A \preceq B \iff \exists f : A \to B \text{ injective}.
$$
:::

::::tabs
:::tab[Halmos Notation (Sections 22-23)]
Halmos writes $X \sim Y$ for equivalence, $X \precsim Y$ for "$Y$ dominates $X$," and $X \prec Y$ for "$Y$ strictly dominates $X$." In this course we write $A \preceq B$ (or $A \precsim B$) interchangeably for weak dominance.
:::

:::tab[Rudin Notation (Definitions 2.1-2.4)]
Rudin writes $A \sim B$ when $A$ and $B$ can be put in 1-1 correspondence ("have the same cardinal number"), uses $J = \mathbb{N}$ and $J_n = \{1, \dots, n\}$, and classifies sets as finite ($A \sim J_n$ or $A = \emptyset$), countable ($A \sim J$), uncountable, or at most countable.
:::
::::

---

## 2. Equivalence and Order Properties

Rudin (2.3) and Halmos (§13) verify that equipotence $\sim$ satisfies all three axioms of an equivalence relation (on any power set $\mathcal{P}(E)$, see [[equivalence-relations-and-partitions]]):

* **Reflexivity:** $A \sim A$, witnessed by the identity map $\mathrm{id}_A$.
* **Symmetry:** If $A \sim B$ via a bijection $f : A \to B$, then $B \sim A$ via $f^{-1} : B \to A$.
* **Transitivity:** If $A \sim B$ via $f : A \to B$ and $B \sim C$ via $g : B \to C$, then $A \sim C$ via the right-to-left composition $g \circ f : A \to C$.

Similarly, Halmos (§§22–23) shows that dominance $\preceq$ behaves like a preorder:

* **Reflexivity and transitivity of $\preceq$:** $A \preceq A$ via $\mathrm{id}_A$, and if $A \preceq B$ and $B \preceq C$, composing the two injections yields $A \preceq C$.
* **Antisymmetry up to $\sim$:** If $A \preceq B$ and $B \preceq A$, then $A \sim B$; this non-trivial theorem is [[theorem-schroder-bernstein]].
* **Transitivity of $\prec$:** If $A \preceq B$ and $B \preceq C$ with at least one strict, then $A \prec C$ (Halmos §23).
* **Finiteness and infinity via $\omega$:** A set $X$ is infinite iff $\omega \preceq X$, and $X$ is finite iff $X \prec \omega$ (Halmos §23).

---

## 3. Quick Litmus Test

1. To prove $A \sim B$, construct an explicit bijection $f : A \to B$ (or exhibit both $A \preceq B$ and $B \preceq A$ and invoke [[theorem-schroder-bernstein]]).
2. To prove $A \preceq B$, check that your map $f : A \to B$ is well-defined and injective; surjectivity is not required.
3. To prove $A \prec B$, verify *both* $A \preceq B$ and that no bijection $A \to B$ can exist.

---

## 4. Examples, Non-Examples, and Comparison

* **Integers and positive integers (Rudin Example 2.5):** $\mathbb{N} \sim \mathbb{Z}$ via $f : \mathbb{N} \to \mathbb{Z}$ defined by $f(n) = n / 2$ for $n$ even and $f(n) = -(n - 1) / 2$ for $n$ odd, listing $0, 1, -1, 2, -2, \dots$.
* **Power set and characteristic functions (Halmos §22):** For every set $A$, $\mathcal{P}(A) \sim 2^A$ by sending each $E \subseteq A$ to its indicator function $\chi_E : A \to \{0, 1\}$.
* **Finite vs. infinite successor (Halmos §22):** For $A^+ = A \cup \{A\}$, we always have $A \preceq A^+$; if $A$ is finite then $A \prec A^+$, whereas if $A$ is infinite then $A \sim A^+$.

:::question[Learner-Generated Example Challenge]
Exhibit two sets $A$ and $B$ such that $A \subsetneq B$ yet $A \sim B$, and verify explicitly that your map is both injective and surjective.
:::

| Relation | Witness Map Required | Reflexive | Symmetric | Transitive |
| :--- | :--- | :--- | :--- | :--- |
| Equipotence $A \sim B$ | Bijection $A \to B$ | Yes | Yes | Yes |
| Dominance $A \preceq B$ | Injection $A \to B$ | Yes | No | Yes |
| Strict dominance $A \prec B$ | Injection $A \to B$, no bijection | No | No (asymmetric) | Yes |
