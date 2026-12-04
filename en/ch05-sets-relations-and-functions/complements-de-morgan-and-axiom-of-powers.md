---
uid: MK-4Q60C5
kind: axiom
subtype: foundational
slug: complements-de-morgan-and-axiom-of-powers
status: canonical
schema_version: 2.0.0
lang: en
title_fa: متمم، قوانین دمورگان و اصل موضوع توان
title_en: Complements, De Morgan Laws, and Axiom of Powers
aliases: []
slogan_fa: متمم‌گیری نسبی، قوانین دمورگان و وجود مجموعهٔ توانی هر مجموعه
slogan_en: Relative complements, De Morgan's laws, and existence of the power set
msc_primary: '03E30'
tracks:
- pure_university
- cs_theory
theory_scope: theory-foundations-to-topology
level: L2_calc_basic
bloom_cognitive: apply
bloom_knowledge: conceptual
dok: 2
sources:
- halmos-nst#Sec5
authors:
- human:arsalan-dalvand
created: '2026-12-03T21:28:44Z'
updated: '2026-12-03T21:28:44Z'
rel_requires:
- axiom-of-unions-and-arbitrary-intersections
- power-set
- set-algebra-laws
tags:
- set-theory
- axiom-of-powers
- complements
- de-morgan-laws
- halmos
- stage1-english
---

:::abstract[Foundational Role of Complements and the Axiom of Powers]
Relative complementation and De Morgan's laws organize subsets inside a fixed ambient set $E$, while the Axiom of Powers guarantees that all subsets of any set $E$ themselves constitute a set $\mathcal{P}(E)$. Together they permit forming complemented collections and proving general De Morgan laws for arbitrary families of subsets (Halmos §5).
:::

---

## 1. Relative Complements, Absolute Complements, and Duality

For any sets $A$ and $B$, the **relative complement** of $B$ in $A$ (or set difference; see [[set-intersection-union-and-difference]]) is defined via Specification without requiring $B \subseteq A$ (Halmos §5):

$$
A \setminus B = \{x \in A : x \notin B\}.
$$

:::note[Halmos Notation Convention]
Halmos writes $A - B$ for relative complement, $A'$ for complement relative to a fixed ambient set $E$, $A + B$ for symmetric difference, and $A \subset B$ for inclusion (Halmos §5). We use the course standards $A \setminus B$, $A^c$, $A \triangle B$, and $A \subseteq B$.
:::

When all sets under discussion are subsets of one fixed ambient set $E$, write $A^c = E \setminus A$. The basic laws of complementation are (Halmos §5; see [[set-algebra-laws]]):

$$
\begin{aligned}
(A^c)^c &= A, & \emptyset^c &= E, & E^c &= \emptyset, \\
A \cap A^c &= \emptyset, & A \cup A^c &= E, & A \subseteq B &\iff B^c \subseteq A^c.
\end{aligned}
$$

The binary **De Morgan laws** state that

$$
(A \cup B)^c = A^c \cap B^c, \qquad (A \cap B)^c = A^c \cup B^c.
$$

Consequently, theorems about subsets of $E$ come in dual pairs (**principle of duality**): replacing every set by its complement, interchanging $\cup$ and $\cap$, and reversing all inclusions produces another theorem (Halmos §5).

Halmos also defines the **symmetric difference** (or *Boolean sum*; see [[symmetric-difference]]) by $A \triangle B = (A \setminus B) \cup (B \setminus A)$, noting that it is commutative and associative, with $A \triangle \emptyset = A$ and $A \triangle A = \emptyset$.

---

## 2. Formal Statement of the Axiom of Powers

:::axiom[Axiom of Powers]{#axiom}
For each set there exists a collection of sets that contains among its elements all the subsets of the given set (Halmos §5):

$$
\forall E\,\exists \mathcal{P}\,\forall X\,(X \subseteq E \implies X \in \mathcal{P}).
$$
:::

Applying the [[axiom-of-specification-and-russells-paradox]] to trim extraneous elements produces the **power set** of $E$ (unique by the [[axiom-of-extension]]; see [[power-set]]):

$$
\mathcal{P}(E) = \{X \in \mathcal{P} : X \subseteq E\} = \{X : X \subseteq E\}.
$$

For small sets, Halmos lists $\mathcal{P}(\emptyset) = \{\emptyset\}$, $\mathcal{P}(\{a\}) = \{\emptyset, \{a\}\}$, and $\mathcal{P}(\{a, b\}) = \{\emptyset, \{a\}, \{b\}, \{a, b\}\}$. A triple has $8$ subsets, and a finite set of $n$ elements has $2^n$ subsets, which explains the name *power set* (Halmos §5).

---

## 3. General De Morgan Laws for Collections of Subsets

Let $\mathcal{C} \subseteq \mathcal{P}(E)$ be a collection of subsets of $E$. Using the Axiom of Powers and Specification on $\mathcal{P}(E)$, Halmos forms the complemented collection

$$
\mathcal{D} = \{X \in \mathcal{P}(E) : X^c \in \mathcal{C}\}.
$$

Its union and intersection are written $\bigcup_{X \in \mathcal{C}} X^c$ and $\bigcap_{X \in \mathcal{C}} X^c$. In this notation, the **general De Morgan laws** take the form (Halmos §5):

$$
\begin{aligned}
\left(\bigcup_{X \in \mathcal{C}} X\right)^c &= \bigcap_{X \in \mathcal{C}} X^c, \\
\left(\bigcap_{X \in \mathcal{C}} X\right)^c &= \bigcup_{X \in \mathcal{C}} X^c.
\end{aligned}
$$

---

## 4. Relative Intersections Inside a Fixed Ambient Set

When restricting attention to collections $\mathcal{C} \subseteq \mathcal{P}(E)$ of subsets of a fixed set $E$, Halmos notes that we may define the relative intersection by $\{x \in E : \forall X \in \mathcal{C}\,(x \in X)\}$ (Halmos §5).

This definition agrees with the standard intersection from [[axiom-of-unions-and-arbitrary-intersections]] whenever $\mathcal{C} \neq \emptyset$, and yields $E$ when $\mathcal{C} = \emptyset$—which is simply the standard intersection of the non-empty collection $\mathcal{C} \cup \{E\}$ (see [[pitfall-unrestricted-comprehension-and-empty-intersection]]).
